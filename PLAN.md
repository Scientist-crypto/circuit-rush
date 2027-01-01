# Circuit Rush: plan

A terminal puzzle game. Draw wires on a grid to get power from the source to every bulb before the timer runs out.

Items marked (suggested) are not decided yet.

## Version 1 rules (suggested)
- The grid has one power source, one or more bulbs, and some walls.
- Move a cursor with the arrow keys. In wire mode, moving also draws wire behind you.
- A bulb lights when a path of wire joins it to the source.
- All bulbs lit before zero: you win. Timer hits zero: you lose.
- Score is the time left. Using less wire can add a bonus later.

Simplification: real circuits need a loop back to the battery. Version 1 only needs a path from the source. A return path could be a hard mode.

```
 CIRCUIT RUSH      level 1      00:42
 . . . . . . . .
 . S ━ ━ ┓ . . .
 . . # # ┃ . B .
 . . . . ┗ ━ ┛ .
 arrows move   space wire on/off   x erase   r reset   q quit
```

## Keys (suggested)
| Key | Action |
|---|---|
| arrows | move (and draw, in wire mode) |
| space | wire mode on/off |
| x | erase wire at the cursor |
| r | reset level |
| q | quit |

## Files
Keep the rules separate from the screen. Then the rules can be tested without opening the app.

| File | Job | Imports Textual? |
|---|---|---|
| `src/circuit_rush/board.py` | grid, wires, which bulbs are lit | no |
| `src/circuit_rush/levels.py` | levels as text, turned into boards | no |
| `src/circuit_rush/app.py` | screens, keys, timer, drawing, `main()` | yes |
| `tests/test_board.py` | tests for the rules | no |

## Milestones
Each one ends with something that works, and at least one commit.

1. **Hello window.** `circuit-rush` opens a Textual app with a title, and `q` quits.
2. **Board logic.** Add wire, remove wire, find lit bulbs. Tests pass. No screen yet.
3. **See it.** Draw a fixed board and move the cursor.
4. **Wire it.** Draw and erase wires. Bulbs light up live.
5. **Rush it.** Countdown, win, lose, reset. This is the first real game.
6. **Levels.** Five or more levels, a menu, and saved best times.
7. **Polish.** Colours, a win effect, a check for terminals that are too small.
8. **Ship.** README, licence, public repo, PyPI package, screenshot, tty form.

Later ideas: coloured power lines that must not cross, switches, logic gates, random levels, a daily puzzle.

## tty rules that matter
From https://tty.hackclub.com/rules and its start guide, read 2026-12-31. They can change, so check again before shipping.

- **Time:** tracked with Hackatime. At least 2 hours to ship; 10 or more goes to the front of the review queue. The Hackatime project must match the repo.
- **AI:** allowed, but must be declared, with how it was used. AI-assisted time counts at one third at most.
- **Own work:** no tutorial copies, and no hours also counted for another event.
- **Repo:** public, real commit history, open-source licence, and a README you wrote yourself (200 bytes or more) with install and run steps.
- **Demo:** must run without building from source. A PyPI package counts. A video does not.
- **Screenshot:** a still image of the app running, at an https link.
- **Account:** Hack Club account with Slack linked, and verified identity, needed to ship.
- Rejected projects cannot be shipped again. "Changes requested" can.

## Who writes what
| Sparky | Assistant |
|---|---|
| All game code and tests | Folder setup and packaging config |
| README | `PLAN.md` and `HANDOFF.md` |
| Levels | Explaining, hints, small examples, reviewing, help with bugs |
