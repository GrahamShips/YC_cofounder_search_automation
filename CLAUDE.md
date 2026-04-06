# YC Cofounder Screener — Claude Code Context

Bash loop that calls Claude Code once per YC Cofounder Matching profile. Each call uses Chrome to read a profile, scores it against a rubric, and appends a row to a CSV via a Python script. Built for Graham Smith — technical cofounder (CTO/CPO) screening for business cofounders (CEO type).

## How to Work on This Project

- **Three files, that's it.** `run.sh` is the loop, `rubric.md` is the scoring prompt, `append_profile.py` is the output tool. Changes should keep this minimal.
- **The rubric is the product.** Most improvements will be edits to `rubric.md` — refining scoring criteria, adding/removing red flags, adjusting output fields.
- **Don't break the contract.** `rubric.md` tells Claude Code to call `append_profile.py` with specific flags. If you change flag names in one, update the other.
- **Test with one profile first.** Always run `./run.sh 1` before running a full batch.

## Architecture

```
run.sh (bash loop, N iterations)
  └─ claude -p --append-system-prompt-file rubric.md
       ├─ Chrome tool: navigate/read YC profile
       ├─ Bash tool: python3 append_profile.py --flags...
       └─ exits after append confirms
```

Each iteration is a fresh Claude Code context. No state carries between calls except:
- Chrome browser stays open (YC session persists)
- `results.csv` accumulates rows via append_profile.py

## Key Constraints

- `append_profile.py` must be the LAST action per call — its confirmation is the exit signal
- First iteration opens YC match; subsequent iterations click next/pass first, then read
- `--max-turns 5` caps tool calls per iteration (read screen, run append, maybe one retry)
- `--dangerously-skip-permissions` required for Chrome + Bash without prompts

## Files

| File | Purpose |
|---|---|
| `run.sh` | Bash loop — `./run.sh [N]`, default 30 |
| `rubric.md` | Scoring rubric, appended to Claude Code system prompt |
| `append_profile.py` | CSV append tool with input validation |
| `results.csv` | Output (auto-created on first run) |

## Scoring Dimensions

- **Cofounder Fit (1-5):** Sales/GTM experience + startup experience + complementarity
- **Idea Viability (1-5):** Generous filter — 3 is default for limited info, only 1-2 are real fails
- **Domain Expertise (1-5):** Professional credibility in their stated problem space
- **sf_bay_area:** true/false, applied as modifier in spreadsheet post-processing

## Commands

- `./run.sh 1` — test single profile
- `./run.sh 30` — full screening batch
- `python3 append_profile.py --help` — show accepted flags
