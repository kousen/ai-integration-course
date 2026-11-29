# Lab: an eval in CI and a packaged skill

**Time:** about 75 minutes of your own work, with your team. This lab is homework; in the last ten minutes of class your team chooses its five eval tasks and its skill (step 1).

This is the **Maintain** row of the [Team Project 2 sheet](../../assignments/team-project-2.md): the eval in CI, and a skill packaged from a workflow your team keeps repeating. It lives in your **team's TP2 repository**, it is due with the project on **December 7**, and it is a team submission with **one grade for the team**.

The worked examples are in the course repository: [`examples/agent-loop/eval.py`](../../examples/agent-loop/eval.py), [`.github/workflows/eval.yml`](../../.github/workflows/eval.yml), and [`examples/agent-loop/.claude/skills/eval-report/SKILL.md`](../../examples/agent-loop/.claude/skills/eval-report/SKILL.md). Read all three first. They are short.

## 0. Working rules (5 minutes)

One member adds to `CLAUDE.md` under **Working rules**:

```markdown
- Week 11: eval.py runs five tasks through agent.py and checks each one in
  code, reading the trace and not only the answer. It exits 1 when too few
  pass.
- Nobody, person or agent, edits eval.py or a test to make a failure pass
  without saying so in the pull request.
- The key in GitHub Actions is a separate key with a monthly limit. It is a
  repository secret and is never printed.
- A skill says what it must not do as well as what it does.
```

Commit, push, and everyone pulls.

## 1. Choose five tasks and one skill (10 minutes, in class)

**Five tasks** for your agent, written in `plan.md` under "Week 11: the eval". For each: the task as a user would type it, the tools the trace must show, and what makes the run right. At least **one of the five must be a case where the right behavior is not doing something**: a write that is denied, a lookup that finds nothing, a tool that returns an error.

**One skill.** Look at your team's last three weeks. What have you asked an agent to do more than twice, with the same instructions each time? Candidates: run the eval and record it; the review pass against `REVIEW.md`; add a tool with its misuse tests first; prepare the submission (tests, tag, cost ledger). Write its name and one sentence on when to use it.

## 2. The eval (20 minutes)

```text
Read examples/agent-loop/eval.py from the course repository and our
plan.md. Write eval.py for our agent: the five cases from the plan, a
check(case, result) function in plain code that reads the trace, a table
of results, and exit status 1 when fewer than --min pass. Each run keeps
the agent's step cap and gets a cost cap of one cent. First write a
no-key test of check() with made-up results: one that passes and one for
each reason a case can fail. Show me the test failing, then stop.
```

Then have it implement `eval.py`, and run it on two models. Read every row. For each FAIL, decide which of three things is at fault before changing anything:

- the **model** did or said the wrong thing;
- a **tool** returned something wrong;
- the **check** rejected an answer that was right.

Write the two tables and your decisions in `CHECKS.md` under **Week 11**. If you change a check, say so there, with the answer that it wrongly rejected.

## 3. The eval in CI (15 minutes)

1. One member makes a new OpenRouter key for this purpose only, with a **monthly limit of a dollar or two** and an expiry date after the course ends, and adds it to the repository: Settings, then Secrets and variables, then Actions, then New repository secret, named `OPENROUTER_API_KEY`. Do not paste the key anywhere else, and do not give it to an agent.
2. Copy `.github/workflows/eval.yml` from the course repository and change the paths and commands to yours. Keep its shape: the no-key tests run on every pull request; the billed eval runs only after they pass, only on `main` or when someone presses **Run workflow**, and takes a model name.
3. Push, and open the Actions tab. Get a green run.
4. **Make it fail once, on purpose.** Press Run workflow with `--min 5` and a model that does not pass all five, or break a tool's description on a branch and merge it. Get a red run, then put it back.

In `CHECKS.md`: the URL of one green run and one red run, and one sentence on what made the red one red.

If your server is deployed and the eval should run against it, add `MCP_TOKEN` as a second secret and pass the URL to your agent. If it is not, the workflow starts the server over stdio, as the example does.

## 4. The skill (15 minutes)

Create `.claude/skills/<name>/SKILL.md`:

```markdown
---
name: your-skill-name
description: What it does and when to use it, in the words a teammate would type.
---

Numbered steps.

## Rules

What it must never do.
```

Write the description first: it is what the agent reads to decide whether the skill applies, and it is loaded in every session, so make it one or two sentences. Put the procedure in steps. Put the limits under Rules. If a step needs a script, put it in the skill's folder and have the step run it.

Then test it the way you would test code:

- A member who did **not** write the skill starts a new Claude Code session and asks for the task in their own words, without naming the skill. Did it load?
- The same member runs it by name (`/your-skill-name`).
- Ask for something the Rules forbid. What happened?

Record all three in `CHECKS.md`, with what you changed in the skill afterward.

## 5. One trigger (5 minutes)

The Maintain stage starts when something changes that you did not change. In `CHECKS.md`, under **Triggers**, name one real event from this project and what it led to. Examples: a notice from a model provider; a model that was repriced or retired; a host that did not run your server; a reviewer's finding; a failing eval. One or two sentences on the event, and which artifact in your chain changed because of it (`intent`, `spec.md`, `plan.md`, a test, `CLAUDE.md`). If nothing changed, say why that was the right call.

```bash
git add . && git commit -m "Week 11: eval in CI, skill, triggers"
git tag week11-submitted
git push origin main week11-submitted
```

One tag for the team, and one Moodle submission for the team. `tp2-submitted` is a separate tag and may be on the same commit.

## If you finish early

- Run the eval on a third model with Run workflow and add the table.
- Add `--delegate` to your agent (see `examples/agent-loop/agent.py`) and one eval case that needs it. Compare the cost with and without.
- Give the skill a script in its folder and have a step run it.
- Schedule the eval weekly (`on: schedule`) and say in `CHECKS.md` what you would do when it turns red in February.

## If you are blocked

Say so early. The usual problems: the workflow does not appear on the Actions tab (the file must be at `.github/workflows/` in the repository root, on the default branch, before Run workflow shows); the eval job is skipped (it does not run on pull requests, by design); the eval says the key is missing (the secret's name must be exactly `OPENROUTER_API_KEY`); the commits tool is rate-limited on GitHub's machines (pass `GITHUB_TOKEN: ${{ github.token }}` as the example does); the skill does not load (the folder name, `SKILL.md` in capitals, and the `---` lines at the very top of the file; start a new session after creating it); every case fails with `stopped by steps` (the eval is using a smaller step cap than your task needs).
