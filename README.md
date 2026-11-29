# CPSC 415-01: AI Integration
## Trinity College, Fall 2026

Course materials for Ken Kousen's Fall 2026 section. Mondays 1:30 to 4:10 PM, MC-225.

**Start with the [syllabus](syllabus.md).** It has the schedule, the grading, and the working method.

Moodle holds announcements, submissions, and grades. Everything else lives here, and this repository is the current version of anything.

## What the course is

A project-based course on building software that uses commercial AI services as components: text generation, retrieval over documents, vision, image generation, and audio in the first half; tool use, the Model Context Protocol, agents, skills, and subagents in the second.

Two ideas run through the semester:

1. **You build everything with a coding agent**, in any language you choose. Python and Java are the shared starting background. Justify project language choices; one guided exercise explores an unfamiliar language.
2. **You work the way AI-native teams work.** Major projects are submitted as a chain of artifacts (intent, spec, plan, tests, pull request) alongside the code, following Anthropic's [AI-Native SDLC Playbook](https://claude.com/blog/the-ai-native-sdlc-playbook). The chain is graded as much as the code. Early labs introduce the stages gradually.

## Repository layout

| Path | What it is |
|---|---|
| `syllabus.md` | The syllabus. Source of truth for dates, grading, and policies. |
| `scripts/` | The `orclaude` launcher that points Claude Code at any OpenRouter model, plus the Windows version, a smoke test, and a settings example. Copied from the [book examples](https://github.com/kousen/claude-code-up-and-running-examples/tree/main/scripts). |
| `weeks/` | Weekly lab handouts and readings, added as the semester goes. Weeks 1 through 6 are available. |
| `assignments/` | Assignment sheets. Weekly sheets through Week 7, plus the Team Project 1 and Individual Portfolio sheets. |
| `slides/` | Weekly Slidev sources and PDF exports. |
| `examples/` | Small reference programs to copy, such as [keeping an API key on the server](examples/key-on-server/), the [guardrail hook](examples/guardrail-hook/), an [image set with a checked critique](examples/image-set/), and a [PR reviewer with a release gate](examples/pr-review/). |

## Submitting work

Major project submissions are Git repositories you own, created from the [artifact-chain template](https://github.com/kousen/artifact-chain-template). On Moodle you submit the repository URL and a git tag. Certificates from Claude Academy are uploaded as PDFs.

## Setup

**[Week 1: Start here](weeks/01/README.md)** — in-class setup, first build, behavior checks, slides, and submission instructions. No preparation beyond a laptop is assumed. Week 1 uses a minimal repository rather than the full artifact template.

[Setup guide](weeks/01/setup.md) · [Lab](weeks/01/lab.md) · [Current slides](slides/week01.md) · [Slides (PDF)](slides/week01.pdf) · [Submission](assignments/week01-first-agent-session.md)

**[Week 2](weeks/02/README.md)** — inside the harness, your first API call from your own program, and the discovery interview that produces the first intent file. Repositories start from the artifact-chain template.

[Setup additions](weeks/02/setup.md) · [Lab](weeks/02/lab.md) · [Slides](slides/week02.md) · [Slides (PDF)](slides/week02.pdf) · [Submission](assignments/week02-chat-client.md)

**[Week 3](weeks/03/README.md)** — structured output, a five-case eval on two models, and the specification, the second artifact in the chain. Teams form; Team Project 1 and the Individual Portfolio are assigned.

[Setup additions](weeks/03/setup.md) · [Lab](weeks/03/lab.md) · [Slides](slides/week03.md) · [Slides (PDF)](slides/week03.pdf) · [Submission](assignments/week03-structured-output.md) · [Team Project 1](assignments/team-project-1.md) · [Portfolio](assignments/portfolio.md)

**[Week 4](weeks/04/README.md)** — retrieval-augmented generation over the course's own pages, the plan (the third artifact in the chain), a one-page REST summary, and keeping the API key on a server for Team Project 1.

[Setup additions](weeks/04/setup.md) · [Lab](weeks/04/lab.md) · [REST in one page](weeks/04/rest.md) · [Slides](slides/week04.md) · [Slides (PDF)](slides/week04.pdf) · [Submission](assignments/week04-rag-plan.md) · [Key on the server](examples/key-on-server/)

**[Week 5](weeks/05/README.md)** — vision models reading receipts, structured output checked by code, the tests (the fourth artifact in the chain), a guardrail hook, and a browser-driven check for Team Project 1.

[Setup additions](weeks/05/setup.md) · [Lab](weeks/05/lab.md) · [Slides](slides/week05.md) · [Slides (PDF)](slides/week05.pdf) · [Submission](assignments/week05-vision-tests.md) · [Guardrail hook](examples/guardrail-hook/)

**[Week 6](weeks/06/README.md)** — image generation through the Image API and the SDK, a critique checked by code and a critic checked by a second model, and the Deploy stage: a reviewed pull request, a reviewing agent against `REVIEW.md`, and a release gate. The lab is homework.

[Setup additions](weeks/06/setup.md) · [Lab](weeks/06/lab.md) · [Slides](slides/week06.md) · [Slides (PDF)](slides/week06.pdf) · [Submission](assignments/week06-image-review.md) · [Image set](examples/image-set/) · [Reviewer and gate](examples/pr-review/)

**[Week 7](weeks/07/README.md)** — Team Project 1 presentations with peer notes, then audio: speech-to-text and text-to-speech as two more request shapes, the transcript checked in code, a spoken interface for the portfolio chatbot with the key on the server, and ten minutes on hosting. The lab is homework.

[Setup additions](weeks/07/setup.md) · [Lab](weeks/07/lab.md) · [Hosting](weeks/07/hosting.md) · [Slides](slides/week07.md) · [Slides (PDF)](slides/week07.pdf) · [Submission](assignments/week07-voice.md) · [Voice loop](examples/voice-loop/)

**[Week 8](weeks/08/README.md)** — Tool use and function calling: the model asks, the program decides. The schema, the four messages, the loop with its cap, the three failure modes (the bad call, the endless loop, the hallucinated tool or result) and the plain code that catches each, side effects and permission. One real tool for the portfolio chatbot, its misuse cases tested with a scripted model. Team Project 2 assigned.

[Setup additions](weeks/08/setup.md) · [Lab](weeks/08/lab.md) · [Slides](slides/week08.md) · [Slides (PDF)](slides/week08.pdf) · [Submission](assignments/week08-tool.md) · [Team Project 2](assignments/team-project-2.md) · [Tool loop](examples/tool-loop/)

**[Week 9](weeks/09/README.md)** — The Model Context Protocol: last week's tool schema, standardized so any host can discover and call it. Host, client, and server over stdio; a Python server whose schemas come from type hints; the same server used by a host with no model and by Claude Code; what the server holds (the credential) and what it cannot see (the user); when a server and when a skill. The lab is each team's own server, a team submission, and is Team Project 2's Build milestone.

[Lab](weeks/09/lab.md) · [Slides](slides/week09.md) · [Slides (PDF)](slides/week09.pdf) · [Submission](assignments/week09-mcp-server.md) · [MCP server](examples/mcp-server/)

**[Week 10](weeks/10/README.md)** — Agents from scratch: last week's host grown into an agent with no framework, by six decisions the program makes. A plan before any tool; errors returned so the model can revise, and a stop when it repeats a failing call; a context budget with summarizing; memory between runs; a person's approval before anything that changes the world; a step cap and a cost cap. Every one tested with a scripted model and no key, then found by name in Claude Code. The lab is each team's own agent connected to its server: Team Project 2's second host.

[Lab](weeks/10/lab.md) · [Slides](slides/week10.md) · [Slides (PDF)](slides/week10.pdf) · [Submission](assignments/week10-agent.md) · [Agent loop](examples/agent-loop/)

**[Week 11](weeks/11/README.md)** — Skills, subagents, harnesses, and the Maintain stage. The Week 9 server deployed to two hosts from one folder, behind a bearer token. A skill as a packaged procedure with rules. A subagent as the agent loop called as a tool, then subagents and agent teams in Claude Code. What a harness is, read through last week's six decisions. Then an eval of five tasks, checked in code, running in GitHub Actions so that a changed model or tool shows up as a red run. The lab is the last row of Team Project 2: the eval in CI and a packaged skill.

[Lab](weeks/11/lab.md) · [Slides](slides/week11.md) · [Slides (PDF)](slides/week11.pdf) · [Submission](assignments/week11-maintain.md) · [Eval workflow](.github/workflows/eval.yml)
