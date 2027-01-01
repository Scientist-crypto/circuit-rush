# Circuit Rush: handoff

Updated 2026-12-31. No passwords or keys belong in this file.

Goal: a Python + Textual puzzle game for Hack Club's tty program. Wire circuits on a grid against a timer.

**State: set up, no game code yet. Nothing committed or pushed.**

## Done
- `PLAN.md` written: rules, files, milestones, tty requirements
- Project folder: `/Users/vaishnavnaryal/Documents/circuit-rush/`, own git repo, branch `main`. Work here only. The setup was copied from `Nudge Investor Concept/circuit-rush/`, which is still there but is the old copy
- Hackatime set up: `~/.wakatime.cfg` has a key and points to Hack Club's server
- VS Code freshly installed, with the WakaTime and Python extensions
- `.venv` on Python 3.12 with Textual 8.2.8, textual-dev 1.8.0, pytest 9.2.0
- `TIMETABLE.md`: 31 December 2026 to 10 January 2027, day by day, 66 hours planned
- `pyproject.toml`: the `circuit-rush` command points at `main()` in `circuit_rush/app.py`

## In progress
Nothing half-finished.

## Next step
1. Open this folder in VS Code, type in a file and save it, then check that `circuit-rush` shows on the Hackatime dashboard. Sort this out before writing much code
2. Sparky writes milestone 1 (hello window) in `src/circuit_rush/app.py`

The `circuit-rush` command gives an import error until that file exists. That is expected.

## Decisions
**Made by Sparky**
- Editor is VS Code, not Vim. No Vim tracker needed
- Python + Textual; grid wiring against a timer; for tty
- Sparky writes about 85% of the code by hand
- Work 6 hours a day until 10 January 2027, 66 hours in total, then start a new project

**Suggested, not decided**
- The version 1 rules and keys in `PLAN.md`
- Ship as a PyPI package
- MIT licence

## Findings
- `Nudge Investor Concept/circuit-rush-steps/` is an AI-written version in 7 runnable steps (tags `step-1` to `step-7`), only for Sparky's private AI training. Not for copying into this folder.
- `circuit-rush-reference/` (small) and `circuit-rush-full/` (colours, bridges, gates, 18 levels, daily, endless) are complete AI-written versions in `Nudge Investor Concept/`, made at Sparky's request for planning and AI testing. Keep them separate; anything copied or retyped from them must be declared to tty.
- At about 7:30 PM IST on 2026-12-31, `circuit-rush` was not showing on the Hackatime dashboard yet. Cause not known. Time that is not tracked does not count.
- `Main.py` is an empty file Sparky started; copied as it is. The `circuit-rush` command does not use it: it looks for `src/circuit_rush/app.py`.
- The name `circuit-rush` returned "not found" on PyPI on 2026-12-31, so it looks free. Not reserved.
- The Mac's default `python3` is 3.15, which Textual 8.2.8 does not list as supported yet. Use the `.venv`.

## How to work with Sparky
- **Guide, don't write the game.** Explain the idea, give a hint or a tiny generic example, then let Sparky write it. Review after. Write game code only when asked.
- One step at a time
- Log any AI help with code below. tty requires it to be declared.
- Sparky writes the README; tty requires that
- Ask before committing, pushing, publishing or signing in
- No Claude attribution in commits

## AI use log
- 2026-12-31: assistant made the folder, `.gitignore`, `pyproject.toml`, `PLAN.md`, `HANDOFF.md`. No game code.
- 2026-12-31: Sparky asked for code to read on one screen and type on the other. Assistant wrote the milestone 1 hello window (about 20 lines) in chat for this. Counts as AI-written even when typed by hand: declare it.
- 2027-01-01: assistant fixed one bug in `src/circuit_rush/boards.py`: deleted the two lines in `Board.__init__` that stored a "W" symbol as a single cell, because wires are pairs of cells. No code added.

## Commands
Run from `circuit-rush/`.
```bash
source .venv/bin/activate
circuit-rush
pytest
```
Without the venv active: `.venv/bin/circuit-rush`
