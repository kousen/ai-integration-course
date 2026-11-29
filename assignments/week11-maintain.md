# Week 11: An eval in CI and a packaged skill

**Due:** Monday, December 7, 2026, 1:30 PM, on Moodle, with Team Project 2.

**Category:** Participation and labs.

Complete the [Week 11 lab](../weeks/11/lab.md) with your team. Submit the **team's TP2 repository** URL and the tag **`week11-submitted`** in the Moodle Week 11 assignment. It is a team submission: one member submits for the team, and the team receives one grade.

This is the Maintain row of [Team Project 2](team-project-2.md). The tag may be on the same commit as `tp2-submitted`.

## At the submitted tag

- `plan.md` with a "Week 11: the eval" section: five tasks, the tools each must use, and what makes each run right. At least one is a case where the right behavior is not doing something.
- `eval.py`: the five tasks run through the team's `agent.py`, each checked in code against the trace, with a results table and exit status 1 when too few pass. A no-key test of the check function, committed before `eval.py`.
- `.github/workflows/eval.yml`: no-key tests on every pull request; the billed eval after them, on `main` and on a manual run that takes a model name. The key is a repository secret.
- `.claude/skills/<name>/SKILL.md`: a skill for a procedure the team repeats, with a description, steps, and rules.
- `CHECKS.md` with a Week 11 section: the eval on two models with a decision for each failure (model, tool, or check); the URLs of one green and one red run in Actions; the three skill trials; one trigger and what it changed.

**No API key in the repository or in any workflow log.**

## What Prof. Kousen will look for

| Evidence | Satisfactory for Week 11 |
|---|---|
| An eval that can fail | Five tasks checked in code from the trace, one of them a refusal, denial, or error case; exit status 1 below the threshold; the check function has its own test. |
| It runs without you | The workflow in the Actions tab with a green run and a red run made on purpose; no-key tests gate the billed job; the key is a secret with a limit. |
| A packaged skill | `SKILL.md` with a description that says when to use it, steps, and rules; tried by a member who did not write it, by description and by name, and once against its rules. |
| Failures are read, not retried | Each FAIL in `CHECKS.md` is assigned to the model, a tool, or the check, with the reason. Any changed check is named. |
| Understanding | Any member can say what in the project would make the eval turn red, what they would do first, and why the skill is a skill and not a tool or a line in `CLAUDE.md`. |

## This week's chain stage

**Maintain.** A change you did not make (a model, a price, a host, a dependency) is a trigger; the eval in CI is how you find out what it did; the result is new intent, or a decision to leave things alone.
