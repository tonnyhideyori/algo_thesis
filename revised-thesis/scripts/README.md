# Scripts for the revised thesis

Run them from this folder, inside a full clone of the repository. They need numpy and matplotlib.

| Script | Purpose | Output |
|---|---|---|
| `compute.py` | All experiments on random boards | `random.json` |
| `single.py` | Results on the original, empty and demonstration boards, and the simulations | `single.json` |
| `stats.py` | Median, mode, variance, standard deviation and quartiles | `stats.json` |
| `figs.py` | All figures, from the three JSON files | `../figures/` |

The JSON files are included, so `figs.py` can be run on its own.
