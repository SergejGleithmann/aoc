# aoc

Advent of Code solutions in several languages.

## Layout

```text
YYYY/paths.json            # index of solutions (one entry per day, optional "parts")
YYYY/dayNN/src/<name>.<ext>
YYYY/dayNN/resources/      # input.txt (not committed), test*.txt
aoc_utils/                 # shared Python helpers
```

**Run everything from the repo root.** Input paths in solutions are relative to it,
e.g. `"2025/day03/resources/input.txt"`.

Puzzle inputs (`input.txt`, `data.txt`) are git-ignored. Download your own into
`resources/`.

## Setup

```sh
npm install        # nbb (ClojureScript), tsx + typescript (JS/TS)
```

| Language      | Run                                                   |
|---------------|-------------------------------------------------------|
| Python        | `python 2025/day03/src/lobby.py`                      |
| Clojure       | Calva: *Jack-in* → `deps.edn`, then evaluate inline   |
| ClojureScript | Calva: *Jack-in* → `nbb`, or `npx nbb path/to/x.cljs` |
| JS / TS       | `npx tsx path/to/x.ts`                                |
| R             | `Rscript 2025/day01/src/secretentrance.r`             |
| Prolog        | `swipl` (run from the file's `src/` folder)           |

Python imports `aoc_utils` from the repo root. VS Code sets `PYTHONPATH` for its
terminals (see `.vscode/settings.json`). Elsewhere, set `PYTHONPATH=.` yourself.
