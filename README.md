# How long is a game of snakes and ladders?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25696159.svg)](https://doi.org/10.5281/zenodo.25696159)

Code and text of Edwin Ismail's master's thesis (University of Passau, 2021).

**New: revised and extended edition, December 2026.** Read it as
[PDF](revised-thesis/how-long-is-a-game-of-snakes-and-ladders.pdf) or
[Markdown](revised-thesis/how-long-is-a-game-of-snakes-and-ladders.md). It
corrects the errors in the submitted thesis, explains the method in more detail
and adds the median, mode, variance and standard deviation.

The [thesis as submitted in 2021](how_long_is_snakes_and_ladders_game.pdf) is
unchanged. Read it together with [ERRATUM.md](ERRATUM.md), which corrects a
simulation bug, an undisclosed data filter and the conclusion.

## How to cite

Please cite the revised edition:

> Ismail, E. B. (2026). *How long is a game of snakes and ladders? Revised and
> extended edition.* Revised edition of a master's thesis, University of Passau,
> 2021. Zenodo. https://doi.org/10.5281/zenodo.25696159

The thesis as submitted:

> Ismail, E. B. (2021). *How long is a game of snakes and ladders?* Master's
> thesis, University of Passau. https://github.com/tonnyhideyori/algo_thesis

The same information is in [CITATION.cff](CITATION.cff).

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
| `revised-thesis/` | Revised edition (PDF and Markdown) with its figures and scripts |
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

## Licence

- **Thesis texts, tables and figures:** [CC BY 4.0](LICENSE-THESIS.md)
- **Code:** [MIT](LICENSE)

Third-party images in the 2021 thesis are not covered.
