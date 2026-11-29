# Week 11: Skills, subagents, harnesses, and keeping it working

**Monday, November 30, 2026 · 1:30–4:10 PM · MC-225**

For ten weeks you have built the parts of an agent by hand: the loop, the tools, the server, the stopping rules. This week is about what goes around them. The server leaves your laptop and runs on a host with a URL and a token. A **skill** packages a procedure your team keeps repeating so any agent can follow it. A **subagent** is the loop called as a tool, with a conversation of its own. A **harness** is the program that holds all of this, and the six decisions from last week are the way to read one. Then the last stage of the chain, **Maintain**: something outside your code changes, and an eval that runs without you says whether your system still works.

By the end of the session, you should be able to:

- Deploy a Python MCP server so both hosts reach it by URL, and say what a public URL obliges you to add.
- Say what changes when the same folder runs as a process that stays up and as a function started per request.
- Write a skill: a description that says when to use it, steps, and rules for what it must not do.
- Say when a procedure belongs in a skill, when in a tool on a server, and when in `CLAUDE.md`.
- Explain a subagent as a loop called as a tool: what it is given, what comes back, and what it costs.
- Say how an agent team differs from subagents.
- Name the parts of a harness and find them in two different ones.
- Put an eval in CI so that it can fail, and name three things a failure can mean.

## Today's materials

1. [Lab: an eval in CI and a packaged skill](lab.md) (homework; due December 7 with Team Project 2)
2. [Week 11 slides (PDF)](../../slides/week11.pdf) · [Slide source](../../slides/week11.md)
3. [Week 11 submission requirements](../../assignments/week11-maintain.md)
4. [Deploying the example server](../../examples/mcp-server/README.md#deploy-it): `app.py`
5. [The agent loop example](../../examples/agent-loop/): `--delegate`, `eval.py`, and the `eval-report` skill
6. [The eval workflow](../../.github/workflows/eval.yml), running in this repository
7. [Team Project 2: Agentic / MCP System](../../assignments/team-project-2.md), due December 7

Setup is the same as last week.

## Our afternoon

| Time | Activity |
|---|---|
| 1:30–1:40 | What is due; December 7; the final |
| 1:40–2:10 | **Deploy. Live A–D:** a token on localhost; one folder on two hosts; Claude Code by URL |
| 2:10–2:30 | **Skills. Live E:** a procedure, packaged and run |
| 2:30–2:40 | Break |
| 2:40–3:10 | **Subagents. Live F–H:** the loop as a tool; a subagent in Claude Code; an agent team |
| 3:10–3:20 | What a harness is |
| 3:20–3:45 | **Maintain. Live I–J:** five tasks checked in code; the same eval in CI |
| 3:45–4:10 | A map of the course for the final; the lab; ten minutes with your team |

## Due today at 1:30 PM

- The [Week 10 submission](../../assignments/week10-agent.md): your team's repository URL and the tag `week10-submitted`.
- The Introduction to Subagents **or** Introduction to Agent Skills certificate, uploaded to Moodle.
- **Team Project 2 milestone:** Deploy, which is one reviewed pull request per team member.

## After class

**Due Monday, December 7, at 1:30 PM:**

- **[Team Project 2](../../assignments/team-project-2.md):** the repository URL and the tag `tp2-submitted`. **Presentations are in class that day:** ten minutes per team plus five for questions.
- The [Week 11 submission](../../assignments/week11-maintain.md): the lab, in your team's TP2 repository, tag `week11-submitted`. One submission and one grade per team. It is the Maintain row of the Team Project 2 sheet, so doing it is finishing the project.

### Reading and viewing to support the work

- [Agent Skills](https://code.claude.com/docs/en/skills) and [Subagents](https://code.claude.com/docs/en/sub-agents) in the Claude Code documentation.
- [Agent teams](https://code.claude.com/docs/en/agent-teams) (experimental): read the limitations before you turn it on.
- [The AI-native SDLC playbook](https://claude.com/blog/the-ai-native-sdlc-playbook): the Maintain stage.

## What comes next

Week 12 (December 7) is the Team Project 2 presentations. Week 13 (December 14) is portfolio walkthroughs and a review of the course. The final is an oral exam on the whole course, twenty minutes each, in finals week (December 17–23); Prof. Kousen will post the sign-up.
