---
name: eval-report
description: Run this project's five-task agent eval on one or more models and record the results in CHECKS.md. Use when asked to run the eval, compare models on the eval, or check whether a model change broke the agent.
argument-hint: "[model ...]"
allowed-tools: Bash(python3 eval.py *), Read, Edit
---

# Eval report

Run the eval for each model named in `$ARGUMENTS`. If none is named, use `minimax/minimax-m3` and `xiaomi/mimo-v2.6-flash`.

1. Check that `OPENROUTER_API_KEY` is set (`python3 -c "import os; print('OPENROUTER_API_KEY' in os.environ)"`). If it is not, stop and say so. Never print the key.
2. For each model, run `python3 eval.py --model MODEL` once, from the directory that holds `eval.py`. Each run is billed, about half a cent. Do not run a model a second time unless the user asks.
3. Append a section to `CHECKS.md` (create the file if it is missing): a heading with today's date, then the table `eval.py` printed for each model, unchanged.
4. For every row marked FAIL, add one line under the table: the case, the reason `eval.py` gave, and which of three things you think is at fault and why: the model (it did or said the wrong thing), a tool (it returned something wrong), or the check (it rejected an answer that was right). Read the case in `eval.py` before deciding.
5. Report in three lines or fewer: passed out of five for each model, total cost, and anything that changed since the previous section in `CHECKS.md`.

## Rules

- Do not edit `eval.py`, `agent.py`, the server, or any test in order to make a case pass. If you think a check is wrong, say so in the report and stop there: changing a check is a decision for a person.
- Do not use `--min` to lower the bar.
- A crash is a result. Record it; do not retry around it.
