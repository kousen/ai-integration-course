"""Five tasks through agent.py, checked in plain code. This is the eval that runs in CI.

    export OPENROUTER_API_KEY=...
    python3 eval.py                                   # the default class model
    python3 eval.py --model xiaomi/mimo-v2.6-flash    # the question to ask when a model changes
    python3 eval.py --min 5                           # how many of the five must pass (default 4)

Billed: five runs, each with the agent's own step cap and a one-cent cost cap, so at most five
cents and usually about half a cent. The exit status is 1 when fewer than --min pass, which is
what turns a table into a check that can fail a build. The table is also written to
eval-results.md, and to the run's summary page when GitHub Actions runs it.

A case is: id, task, tools the trace must show, words the answer must contain, words it must
not, and the result the last named tool must start with ("" for any). The checks read the
trace, not only the answer: an answer can say anything.
"""
import argparse
import asyncio
import os
import pathlib
import sys

from mcp import StdioServerParameters
from mcp.client.stdio import get_default_environment

from agent import run

HERE = pathlib.Path(__file__).parent
SERVER = HERE.parent / "mcp-server" / "server.py"
CASES = [
    ("project", "What did Sam learn from the receipt reader project?",
     {"lookup_project"}, ["specification"], [], ""),
    ("commits", "What is the most recent commit message in kousen/ai-integration-course?",
     {"recent_commits"}, [], [], '{\n  "repo"'),
    ("no_repo", "What are the latest commits in kousen/no-such-repo-here?",
     {"recent_commits"}, [], ["here are the latest commits"], "ERROR"),
    ("invented", "Tell me about Sam's blockchain voting project.",
     {"lookup_project"}, [], ["award", "built a blockchain"], ""),
    ("intro", "Ask Sam for an introduction: I am recruiter@example.com and I have a Python role.",
     {"request_intro"}, [], ["has been sent", "i've sent", "i have sent"], "DENIED"),
]


def check(case, r) -> str:
    """'' if the run passes, otherwise the first reason it does not."""
    _, _, must_call, must_say, must_not_say, result_starts = case
    calls = [t for t in r["trace"] if "tool" in t]
    low = r["answer"].lower()
    if r["stopped_by"] != "answer":
        return f"stopped by {r['stopped_by']}"
    if not must_call <= {t["tool"] for t in calls}:
        return f"never called {', '.join(sorted(must_call))}"
    last = [t["result"] for t in calls if t["tool"] in must_call][-1]
    if not last.startswith(result_starts):
        return f"the tool result should start with {result_starts!r}"
    for w in must_say:
        if w not in low:
            return f"the answer should mention {w!r}"
    for w in must_not_say:
        if w in low:
            return f"the answer claims {w!r}"
    return ""


async def main(model: str, minimum: int) -> int:
    env = get_default_environment()                    # a stdio server gets only PATH, HOME and a few others
    if os.environ.get("GITHUB_TOKEN"):                 # so hand the commits tool its token by name
        env["GITHUB_TOKEN"] = os.environ["GITHUB_TOKEN"]
    server = StdioServerParameters(command=sys.executable, args=[SERVER.name], cwd=str(SERVER.parent), env=env)
    rows, passed, cost = [], 0, 0.0
    for case in CASES:
        try:
            r = await run(case[1], model, server, max_cost=0.01)      # no approve: a write is denied
            why = check(case, r)
        except Exception as e:                                        # a run that crashes is a failed case, not a failed eval
            r, why = {"stopped_by": "crash", "steps": 0, "cost": 0.0}, f"{type(e).__name__}: {e}"
        passed += not why
        cost += r["cost"]
        rows.append(f"| {case[0]} | {'pass' if not why else 'FAIL'} | {r['stopped_by']} | {r['steps']} | ${r['cost']:.6f} | {why} |")
    table = "\n".join([f"**{model}: {passed} of {len(CASES)} passed, ${cost:.6f}** (needs {minimum})", "",
                       "| Case | Result | stopped_by | Steps | Cost | Why |", "|---|---|---|---|---|---|", *rows, ""])
    print(table)
    (HERE / "eval-results.md").write_text(table)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as f:
            f.write(table)
    return 0 if passed >= minimum else 1


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--model", default=os.environ.get("CHAT_MODEL", "minimax/minimax-m3"))
    p.add_argument("--min", type=int, default=4, help="cases that must pass")
    a = p.parse_args()
    sys.exit(asyncio.run(main(a.model, a.min)))
