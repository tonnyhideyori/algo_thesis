# How long is a game of snakes and ladders?

Code and text of Edwin Ismail's master's thesis (University of Passau, 2021).

**Read [ERRATUM.md](ERRATUM.md) together with the thesis PDF.** It corrects a
simulation bug, an undisclosed data filter and the conclusion.

## Reproduce the corrected numbers

    pip install -r requirements.txt
    python3 reproduce.py

This takes about a minute and prints every recomputed number used in the
erratum. It needs a full clone, because the thesis's random boards are read
from the git history (commit 340682e).

## Contents

| Path | Purpose |
|---|---|
| `how_long_is_snakes_and_ladders_game.pdf` | Thesis as submitted, unchanged |
| `reproduce.py` | Recomputes the corrected results |
| `game/` | Simulation and random board generation |
| `markov_chain/` | Markov chain models |
| `random.js` | JavaScript harmonic simulation (needs `npm install`) |
| `thesis_programs/` | Small demos |
| `final.ipynb`, `visual.ipynb` | Original plotting notebooks, unchanged |

## Known limits

- The notebooks read a `results/` folder that was never committed, so they do
  not run from this repository. They also still contain the 10,000-turn filter
  described in the erratum.
- `avg-harmjs.txt` was produced before the bug fix. `random.js` now writes to
  `avg-harmjs-corrected.txt`.
- The original random boards were generated without a seed. The generator
  scripts now use a fixed seed, so they will not recreate those exact boards.
