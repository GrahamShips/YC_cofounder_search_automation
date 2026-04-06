# YC Cofounder Screener

Bash loop that uses [Claude Code](https://claude.ai/claude-code) Subscription + Chrome to auto-screen YC Cofounder Matching profiles. Each iteration reads a profile, scores it against a rubric, and appends a row to `results.csv`.

## Usage

```bash
./run.sh 1    # test with one profile
./run.sh 30   # screen 30 profiles
```

Requires: Claude Code CLI with Chrome integration, Python 3, an active YC Cofounder Matching session in Chrome.

## How it works

`run.sh` loops N times. Each iteration launches a fresh `claude -p` call that:
1. Navigates Chrome to the next YC match
2. Reads and scores the profile per `rubric.md`
3. Appends a row to `results.csv` via `append_profile.py`
4. Optional - paste rows from CSV to google sheets to sort/toggle/manipulate etc.

## Adapting for yourself

1. **`CLAUDE.md`** — Replace Graham's bio/context with yours
2. **`rubric.md`** — Rewrite the Context section with your background, update scoring criteria to match what you're looking for in a cofounder
3. **`append_profile.py`** — Add/remove columns in `HEADERS` and the `argparse` flags if you want different fields
4. **`rubric.md` Output section** — Keep flag names in sync with `append_profile.py` if you change either
