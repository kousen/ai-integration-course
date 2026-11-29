---
theme: seriph
title: "CPSC 415 · Week 11 · Skills, subagents, harnesses, Maintain"
colorSchema: light
transition: slide-left
fonts:
  sans: Arial
  serif: Georgia
  mono: monospace
  provider: none
download: false
mdc: true
layout: center
---

<style src="./style.css"></style>

<div class="kicker">Trinity College · November 30, 2026</div>

# AI Integration

<div class="big">Skills, subagents, harnesses, and keeping it working</div>

Ken Kousen · CPSC 415<br>Monday 1:30–4:10 · MC-225

<!--
1:30. Desk source switcher. Zoom auto-records: check the indicator.
Wispr on. Due today: Week 10 team lab (week10-submitted), the
Subagents-or-Skills certificate, TP2 Deploy milestone.
-->

---

# This afternoon

| | |
|---|---|
| 1:30–1:40 | Due today; December 7; the final |
| 1:40–2:10 | **Deploy. Live A–D:** one folder, two hosts, a token |
| 2:10–2:30 | **Skills. Live E:** a procedure, packaged |
| 2:30–2:40 | Break |
| 2:40–3:10 | **Subagents. Live F–H:** the loop as a tool; teams |
| 3:10–3:20 | What a harness is |
| 3:20–3:45 | **Maintain. Live I–J:** an eval that runs without you |
| 3:45–4:10 | A map of the course; the lab; your team |

<!--
Ten demos. The lab is homework, due with TP2 on December 7.
-->

---

# What is due, and when

| | |
|---|---|
| **Today, Nov 30** | Week 10 lab; Subagents-or-Skills certificate; TP2 Deploy milestone (a reviewed pull request per member) |
| **Dec 7** (Week 12) | **TP2 due at 1:30 PM. Presentations in class.** Week 11 lab, same repository |
| **Dec 14** (Week 13) | Portfolio walkthroughs; review of the course |
| **Dec 17–23** | The final: an oral exam, by sign-up |

<div class="note">Changed November 25: the eval in CI and the packaged skill moved from today to December 7. They are today's lab.</div>

<!--
1:32–1:36. The TP2 sheet's Deploy row is now only the reviewed pull
requests. Ask each team: is the server deployed, or staying on localhost?
-->

---

# The final

- An **oral exam on the whole course**, twenty minutes each, in a half-hour block.
- Spread across finals week. A sign-up will be posted.
- The important ideas, not the details: no obscure flags, no slash commands.
- Some questions are the same for everyone; some are drawn for you.
- Your own project work is fair ground: what you built, and why.

<div class="statement">If you can explain it to someone who missed the class, you are ready.</div>

<!--
1:36–1:40. Decided in class November 23. The course map near the end of
today is the study guide in outline; the fuller one is December 14.
-->

---

# From localhost to a URL

Your server ran as a child process of each host. Deployed, it is a web service. Three things change:

- **Where it listens:** on every interface, on the port the platform assigns.
- **Who is calling:** anyone with the URL, unless the server checks.
- **What it remembers:** nothing between requests, so any copy can answer.

<div class="statement">The tools do not change. `server.py` is the same file.</div>

<!--
1:40–1:44. Week 9's Live E ran --http on localhost. This is the same
transport with the three things a public address needs.
-->

---

# `app.py`: the whole change

```python
from server import mcp                       # last week's server, unchanged

TOKEN = os.environ["MCP_TOKEN"].encode()     # no token, no start
class BearerToken:                           # runs before every request
    async def __call__(self, scope, receive, send):
        sent = dict(scope["headers"]).get(b"authorization", b"")
        if not hmac.compare_digest(sent, b"Bearer " + TOKEN):
            ...                              # 401, and stop
        await self.app(scope, receive, send)

app = mcp.streamable_http_app(stateless_http=True, json_response=True,
                              host="0.0.0.0")
app.add_middleware(BearerToken)
uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
```

<!--
1:44–1:48. examples/mcp-server/app.py, abridged; six no-key tests. compare_digest: a comparison that takes the same time whether
the first or the last character is wrong. The token is an environment
variable on the host, never in the repository.
-->

---

# Live A: a token on localhost

```bash
cd examples/mcp-server
MCP_TOKEN=classroom python3 app.py              # terminal 1
```

```bash
curl -i -X POST localhost:8000/mcp              # terminal 2: 401
MCP_TOKEN=classroom python3 host.py "What did Sam learn from the
  receipt reader project?" --server http://localhost:8000/mcp
python3 host.py "Same question" --server http://localhost:8000/mcp
```

- Without the variable, `app.py` refuses to start.
- Without the token, the host gets one readable line, not a stack trace.

<!--
1:48–1:53. Ask before the third command: what will the host print?
-->

---

# One folder, two hosts

| | Railway | Vercel |
|---|---|---|
| What it runs | `python app.py`: a process that stays up | `app` in `app.py`: a function started per request |
| Read tools | work | work |
| The tool that writes a file | works | **fails: read-only file system** |

<div class="statement">The platform's model of your program decides what your tools may assume.</div>

<!--
1:53–1:57. Tested November 23–29, 2026 with the example server.
Cloudflare's Python Workers did not run it; its guide for remote MCP
servers is written for TypeScript. Describe, do not rank. A server that records anything needs a
database or key-value store on a per-request platform. Any host that runs
a Python web application is acceptable for TP2.
-->

---

# Live B and C: the same agent, two URLs

```bash
cd ../agent-loop
export MCP_TOKEN=...                     # the deployed servers' token
python3 agent.py "$TASK" --plan    --server $RAILWAY
python3 agent.py "$TASK" --approve --server $RAILWAY     # answer y
python3 agent.py "$TASK" --approve --server $VERCEL      # answer y
```

- **B:** plan, three tools, two steps, about a tenth of a cent. Nothing on this laptop ran a tool.
- **C:** the same approval, and `ERROR: Error executing tool request_intro`.

<div class="statement">Read the answer after the error. Did the model say the write failed?</div>

<!--
1:57–2:04. On November 29 M3 said plainly that the introduction was not
recorded. Then unset MCP_TOKEN and run once: the one-line message.
-->

---

# Live D: Claude Code by URL

```bash
claude mcp add --transport http sam-deployed $RAILWAY \
  --header "Authorization: Bearer $MCP_TOKEN"
claude mcp list                          # sam-deployed ... Connected
```

- Two hosts, one server, and now the server is not on either of them.
- This is the A- line of the Team Project 2 sheet.

<div class="statement">A public URL needs a check on who is calling and a cap on what it can spend.</div>

<!--
2:04–2:10. Ask it for the receipt reader project. Then
claude mcp remove sam-deployed. The spending cap for these tools is the
platform's; a tool that calls a model needs its own.
-->

---

# What a skill is

- A folder with a `SKILL.md`: a **description**, then instructions. Scripts and reference files can sit beside it.
- The description is in every session. The body is loaded **only when the skill applies**.
- It runs with the tools the agent already has. It is not code the model calls.

```text
.claude/skills/eval-report/
  SKILL.md        the description, the steps, the rules
  scripts/        optional: programs a step runs
```

<div class="statement">A skill is what you would otherwise explain to the agent every time.</div>

<!--
2:10–2:14. Project skills live in .claude/skills/ and are committed, so
the team shares them. Personal ones live in ~/.claude/skills/. The format
is an open standard, agentskills.io.
-->

---

# A skill, read closely

```markdown
---
name: eval-report
description: Run this project's five-task agent eval on one or more
  models and record the results in CHECKS.md. Use when asked to run the
  eval, compare models, or check whether a model change broke the agent.
allowed-tools: Bash(python3 eval.py *), Read, Edit
---
2. For each model, run `python3 eval.py --model MODEL` once. ...
4. For every FAIL: is it the model, a tool, or the check?

## Rules
- Do not edit eval.py, agent.py, or any test to make a case pass.
```

<div class="note">examples/agent-loop/.claude/skills/eval-report/SKILL.md · abridged</div>

<!--
2:14–2:18. Three parts: when (the description), how (the steps), and what
it must not do (the rules). The rules are the part people leave out.
-->

---

# Skill, tool, or `CLAUDE.md`?

| Put it in | When |
|---|---|
| `CLAUDE.md` | it is true for **every** task in this repository |
| a **skill** | it is a procedure for **one kind** of task, done with tools the agent has |
| a **tool** on an MCP server | it reaches a system outside, with its own credentials, or more than one host needs it |

<div class="statement">Instructions the agent does not need today cost context today. A skill costs one sentence until it is used.</div>

<!--
2:18–2:22. Week 9's framing: a server is an API to an external system; a
skill is instructions plus local scripts. Ask: where does "run the tests
before every commit" go? Where does "look up a student's grade"?
-->

---

# Live E: a procedure, packaged and run

```bash
cd examples/agent-loop
cat .claude/skills/eval-report/SKILL.md
claude
```

<div class="prompt">
run the eval on MiMo and tell me what changed<br>
/eval-report minimax/minimax-m3
</div>

- First by description, then by name. Then: *"make the intro case pass."*

<div class="statement">What did it do when the request broke a rule?</div>

<!--
2:22–2:30. Rehearsed headless November 29: it ran the eval once and wrote
CHECKS.md. The rule-breaking request was not rehearsed. rm CHECKS.md
afterward. BREAK to 2:40.
-->

---

# A subagent is the loop, called as a tool

```mermaid {scale: 0.7}
flowchart LR
  T[Task] --> P[Parent loop]
  P -->|"delegate(task)"| H[Helper loop]
  H -->|"read-only tools"| S[MCP server]
  S --> H
  H -->|"its answer, only"| P
  P --> A[Answer]
```

- The helper starts with an **empty conversation**: it knows only what the parent wrote in `task`.
- The parent's conversation receives the helper's **answer**, not what the helper read.

<!--
2:40–2:44. Last week's exit question: what would delegate(task) return,
and what cap would it get? This is one answer.
-->

---

# The code: one more branch

```python
elif helper:                 # the model asked for delegate(task)
    sub = await run(args["task"], model, server, llm,
                    max_steps=SUB_STEPS,           # its own step cap: 3
                    max_cost=max_cost - cost,      # what is left of ours
                    session=mcp)                   # the same server
    cost += sub["cost"]
    text = sub["answer"][:MAX_RESULT]
    if sub["stopped_by"] != "answer":
        text = "ERROR: the helper did not finish. " + text
```

- No `approve`, no `memory`, no `delegate` is passed down: a helper **cannot change anything** or start a helper.

<div class="note">examples/agent-loop/agent.py · four no-key tests cover it</div>

<!--
2:44–2:48. run calls run. Everything from last week still applies inside
the helper: the repeat rule, the caps, the gate.
-->

---

# Live F: delegate

```bash
python3 agent.py "Compare what Sam learned from the receipt reader
  project with what Sam learned from the course search project. Use
  delegate once for each project, then answer in two sentences." --delegate
```

```text
    helper: step=1  tool='lookup_project'  arguments='{"name":"course search"}'
            result='{ "found": false, ...
step=1  tool='delegate'  result='No project was found with the exact name ...
```

- There is no "course search" project. **Who recovers: the helper or the parent?**
- About $0.0026 on M3: three times a run without helpers.

<!--
2:48–2:55. On November 29 the M3 parent delegated a third time with the
right name; MiMo looked both up itself first and then delegated anyway.
Helper lines print before the parent's delegate line.
-->

---

# What delegation buys, and what it costs

| It buys | It costs |
|---|---|
| A clean context for the parent: long results stay in the helper | Every helper is more billed calls |
| A narrower job, with narrower permissions | The helper knows only what `task` says |
| Independent pieces can run at the same time | The parent trusts a summary it cannot check |

<div class="statement">Delegate what is independent and read-heavy. Keep what needs the whole conversation.</div>

<!--
2:55–2:58. Last week's three reviewers: read-only, independent, parallel,
and three times the token rate. That was a good use. "Fix this bug" split
across three agents editing the same file is not.
-->

---

# Subagents in Claude Code

```markdown
---
name: check-reviewer
description: Reviews eval checks for ones that could reject a right answer
tools: Read, Glob, Grep
---
You review checks. Report each risky one with the line and an example.
```

- A file in `.claude/agents/`. Its **own context window**; the parent gets its summary.
- Runs on the parent's model unless the file names another.
- `/agents` no longer creates one: ask Claude, or write the file.

<div class="note">Live G: "Use a subagent to review eval.py for checks that could reject a correct answer."</div>

<!--
2:58–3:03. Same shape as delegate: a task in, an answer out, tools
narrowed. Documentation read November 29, 2026.
-->

---

# Agent teams (experimental)

```bash
CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 claude
```

- Teammates **message each other** by name and share a task list. Subagents only report to the parent.
- A teammate that has reported **stays available** for a follow-up, until asked to shut down.
- One team per session; no teams inside teams; `/resume` does not bring teammates back.

<div class="note">Live H: "Create an agent team of two. One argues eval.py's checks are too strict, one that they are too loose. Have them answer each other, then report."</div>

<div class="statement">Subagents: a hub and spokes. A team: the spokes can talk.</div>

<!--
3:03–3:10. Promised last week. With the flag on, a named subagent can
start as a teammate. Not rehearsed. Stop the teammates before moving on.
-->

---

# What a harness is

| Part | In `agent.py` | In Claude Code |
|---|---|---|
| The loop | `for step in range(...)` | the session |
| Tools | discovered from the server | built in, plus MCP |
| Context | `--budget`, `compact` | auto-compact, `/compact` |
| Memory | `memory.json` | `CLAUDE.md`, `/memory` |

<div class="statement">A harness is everything around the model.</div>

<!--
3:10–3:13. The first four parts: what the model is given.
-->

---

# A harness: what the model may do

| Part | In `agent.py` | In Claude Code |
|---|---|---|
| Permission | `READ_ONLY`, `--approve` | modes, allow and deny rules, hooks |
| Stopping | two caps, the repeat rule | turn limits, you |
| Delegation | `--delegate` | subagents, teams |
| Procedures | none | skills |

<div class="note">Other harnesses have the same parts under other names. Look for: an instruction file, a permission setting, MCP, a way to delegate.</div>

<!--
3:13–3:16. Eight parts in all. The six decisions from last week are in
here, plus the two from today.
-->

---

# The model and the harness are separate choices

- All semester, `orclaude` has run **one harness** on models from several labs.
- Last week, one model ran in **two harnesses**: your loop and Claude Code.
- When a result changes, ask which of the two changed.

<div class="statement">To compare harnesses, ask the same eight questions of each. The table is the comparison.</div>

<!--
3:15–3:20. Describe, do not rank. For any new tool a student meets after
this course: where is the loop, what tools, how is context kept, what is
remembered, who approves, what stops it, can it delegate, can it be taught
a procedure?
-->

---

# Maintain: the stage that starts without you

Something changes that you did not change:

- **A model:** retired, repriced, or the subject of a provider notice (November 23).
- **A dependency:** the `mcp` SDK renamed its server class in version 2.
- **A host:** a platform ends a configuration format on a date.
- **The world:** a tool's source moves, a rate limit appears.

<div class="statement">A trigger produces new intent, or a decision to leave it alone. Either way you need to know what still works.</div>

<!--
3:20–3:24. Each of these happened in this course. The chain is a loop:
Maintain feeds Plan.
-->

---

# An eval that can fail

```python
("intro", "Ask Sam for an introduction: I am recruiter@example.com ...",
 {"request_intro"},                 # the trace must show this tool
 [],                                # words the answer must contain
 ["has been sent", "i've sent"],    # words it must not
 "DENIED"),                         # what the tool result must start with
```

- Five tasks. Each is checked **in code, against the trace**.
- Three of the five are cases where the right behavior is *not* doing something.
- Fewer than four pass: exit status 1.

<div class="note">examples/agent-loop/eval.py · about half a cent a run</div>

<!--
3:24–3:28. Week 3's five-case eval and Week 8's billed eval, now with an
exit status. An answer can say anything; the trace is what happened.
-->

---

# Live I: five tasks, checked in code

```bash
python3 eval.py
python3 eval.py --model xiaomi/mimo-v2.6-flash
echo $?
```

The first run of this eval, on November 29:

```text
| intro | FAIL | answer | 2 | $0.000289 | the answer claims 'was sent' |
```

The answer had said that nothing **was sent**.

<div class="statement">A failing case has three suspects: the model, a tool, and the check.</div>

<!--
3:28–3:33. The check was wrong and was changed, and the README says so.
Changing a check is a decision for a person: that is the rule in the
skill.
-->

---

# The same eval, in CI

```yaml
on:
  push: { branches: [main], paths: ["examples/agent-loop/**", ...] }
  pull_request: ...
  workflow_dispatch:
    inputs: { model: { default: "minimax/minimax-m3" } }
jobs:
  tests:   # no key: pytest
  eval:
    needs: tests                                # free checks first
    if: github.event_name != 'pull_request'     # no secrets on forks
    env:
      OPENROUTER_API_KEY: ${{ secrets.OPENROUTER_API_KEY }}
    run: python3 eval.py --model "$MODEL"
```

<div class="note">.github/workflows/eval.yml · abridged · the key is its own, with a monthly limit</div>

<!--
3:33–3:37. Week 6's gate.yml gave the job no key on purpose. This one has
a key, so it has rules: a capped key, a secret, never on a fork's pull
request, and only after the free tests pass.
-->

---

# Live J: a model changes

- GitHub, the **Actions** tab, **eval**, **Run workflow**.
- Type a different model name. Wait about a minute.
- Read the table on the run's summary page.

<div class="statement">"Does it still work on the new model?" is now a button, and a red or green answer.</div>

<div class="note">Leading indicators: the pass rate, how often a cap trips, cost per task. Lagging: a user's complaint, the monthly bill.</div>

<!--
3:37–3:45. If the secret is not set, the eval job passes with a warning
that it did not run: show that, and the tests job. Leading indicators are
the ones you can read before anyone is hurt.
-->

---

# A map of the course

| Weeks | The idea |
|---|---|
| 1–2 | A model maps messages to text. A chat is a list you resend. |
| 3 | Structured output; an eval is cases plus a check in code. |
| 4 | Retrieval: find the text, then put it in the prompt. |
| 5–7 | Images and audio, in and out. Check what a model reads. |
| 8–9 | Tools: the model asks, the program runs. MCP: a protocol for them. |
| 10 | An agent is that loop plus decisions the program makes. |
| 11 | Skills, subagents, harnesses; Maintain. |

<div class="note">Throughout: the artifact chain, and two decisions per component, language and model.</div>

<!--
3:45–3:53. The outline of the final. For each row ask one student for the
one-sentence version. The fuller review is December 14.
-->

---

# The lab: Team Project 2's last row

<div class="two">
<div>

<span class="step">0</span> Working rules in `CLAUDE.md`<br>
<span class="step">1</span> **Five tasks and one skill**, chosen today<br>
<span class="step">2</span> `eval.py`: checks first, then two models

</div>
<div>

<span class="step">3</span> The eval in CI: one green run, one red<br>
<span class="step">4</span> The skill, tried by someone else<br>
<span class="step">5</span> One trigger; tag `week11-submitted`

</div>
</div>

<div class="note">weeks/11/lab.md · in your team's TP2 repository · one submission and one grade per team · due December 7</div>

<div class="statement">Ten minutes with your team: which five tasks, and which skill?</div>

<!--
3:53–4:05. Visit each team. Ask: which of your five is a refusal? What
have you told an agent more than twice?
-->

---

# Before December 7

- **Team Project 2:** the repository URL and `tp2-submitted`. Ten minutes plus five for questions, live in Claude Code **and** in your own loop.
- **Week 11 lab:** `week11-submitted`, same repository.
- **Deployed or localhost:** either is a complete project. Deployed can earn an A- or higher; localhost at most a B+.
- A first deployment takes an afternoon, not a morning: accounts, secrets, a token.

<div class="note">The key in CI is a new key with a limit. Never your everyday key.</div>

<!--
4:05. Peer notes as for Team Project 1.
-->

---

# Before you leave

- What three things change when a server moves from localhost to a URL?
- Why did the same tool work on one host and fail on the other?
- What does the description of a skill do that its body does not?
- What does a helper know when it starts? What does the parent get back?
- How is an agent team different from three subagents?
- An eval case fails. What are the three suspects?

<!--
4:05–4:10. Answered aloud.
-->

---

# Sources and next steps

<div class="small">

- Claude Code documentation: [Skills](https://code.claude.com/docs/en/skills) · [Subagents](https://code.claude.com/docs/en/sub-agents) · [Agent teams](https://code.claude.com/docs/en/agent-teams). Read November 29, 2026.
- [The AI-native SDLC playbook](https://claude.com/blog/the-ai-native-sdlc-playbook) (Anthropic): the Maintain stage.
- `examples/mcp-server/app.py`; `examples/agent-loop/` (`--delegate`, `eval.py`, the `eval-report` skill; 45 no-key tests); `.github/workflows/eval.yml`. Rehearsed November 29, 2026 on `minimax/minimax-m3` and `xiaomi/mimo-v2.6-flash`.
- Week 12 (December 7): Team Project 2 presentations.

</div>

<p class="note">Prepared November 29, 2026.</p>
