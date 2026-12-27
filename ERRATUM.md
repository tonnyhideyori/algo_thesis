# Erratum

**Thesis:** How long is a game of snakes and ladders?, Edwin Ismail, University of Passau, 2021
**Erratum date:** 25 December 2026

This erratum corrects three points. The submitted PDF is unchanged. The
recomputed numbers below come from `reproduce.py`.

The other results have not all been rechecked. The Markov chain values in
Table 1 (uniform die) and Table 3 (harmonic die) were recomputed and are correct.

## 1. The harmonic simulation counted some turns twice

**Affects:** section 6.1, Figure 30, Listing 4 (`simulation_harmonic`).

The thesis reports that the simulation and the Markov chain disagree for the
harmonic die, and suggests studying the Mersenne Twister as the cause. The
random number generator is not the cause. When a roll went past square 100, the
simulation added two turns instead of one. The JavaScript version had the same
error, so the two simulations agreed with each other.

The examiner had already pointed out, when the thesis was assessed, that the
random number generator was not at fault and that the cause had to be an error in
the program. The error has now been located and corrected.

With the error removed, simulation and Markov chain agree (original board,
100,000 games per row):

| Sides | Corrected simulation (± standard error) | Markov chain |
|---:|---:|---:|
| 6 | 51.41 ± 0.12 | 51.48 |
| 8 | 43.83 ± 0.10 | 44.08 |
| 15 | 31.75 ± 0.06 | 31.73 |
| 41 | 22.70 ± 0.05 | 22.63 |
| 69 | 21.73 ± 0.05 | 21.75 |
| 100 | 22.27 ± 0.05 | 22.27 |

The 8-sided row is the furthest from the exact value, at 2.5 standard errors. A
separate run of 800,000 games gave 44.04 ± 0.03, so this is chance.

**Corrections**

- The simulated minimum of 26.804 turns with a 41-sided die is withdrawn. The
  minimum is 21.755 turns with a 69-sided die, as in Table 3.
- The recommendation to study the Mersenne Twister is withdrawn.
- Table 3 and the other harmonic results come from the Markov chain and are not
  affected.

## 2. Boards with very long games were left out of the averages

**Affects:** section 4.1 and the figures that average over random boards, above
all Figure 10 (snakes only).

The plotting notebooks dropped every board with an expected length of 10,000
turns or more, or with an invalid result. The thesis does not mention this.

The table uses the snake boards stored in the git history (1,000 per row,
6-sided die). They give values close to those in the thesis, but not identical
(547 against 539 turns for 13 snakes), so they may not be the exact set used.

| Snakes | Boards dropped | of which cannot be finished | Mean after filter | Mean of all finishable boards | Median of all boards |
|---:|---:|---:|---:|---:|---:|
| 10 | 0 | 0 | 222 | 222 | 194 |
| 13 | 1 | 1 | 547 | 547 | 461 |
| 14 | 2 | 2 | 755 | 755 | 624 |
| 17 | 20 | 11 | 2,075 | 2,170 | 1,666 |
| 20 | 213 | 25 | 4,558 | 7,175 | 5,290 |
| 24 | 842 | 87 | 6,406 | 36,930 | 26,546 |

Up to about 16 snakes the filter changes the mean by less than 1%. At 20 snakes
the filtered mean is far too low.

With snakes only, a board cannot be finished if six snake heads stand on
consecutive squares, because a 6-sided die cannot jump over them. With six or
more random snakes this can always happen, so the mean over all random boards is infinite. The median,
together with the share of boards that cannot be finished, is the better summary.

For equal numbers of snakes and ladders, the filter removed at most 3 of 1,000
boards per row, all of them impossible to finish. The "original rule" column of
Table 2 is therefore correct as a mean over finishable boards.

**Corrections**

- The means for snakes only in section 4.1.1 and Figure 10 are means after
  removing boards of 10,000 turns or more. From 17 snakes upward they
  underestimate the game length.
- The statement that game length grows with the number of snakes still holds. The
  true growth is faster than Figure 10 shows.

## 3. The conclusion about the best die was wrong

**Affects:** section 5.2 and section 6.

The conclusion says that the 15-sided uniform die gives the lowest average length
among all die distributions. This contradicts the abstract and Table 3.
Section 5.2 also says that 15 sides is the best uniform die for any arrangement of
snakes and ladders. This contradicts section 4.2.3.

Average length in turns (1,000 boards from the git history per row, except the
original board; uniform dice from 2 to 40 sides tested):

| Board | Best uniform die | Uniform, 15 sides | Harmonic, 69 sides | Harmonic, 100 sides |
|---|---:|---:|---:|---:|
| Original board | 25.81 (15 sides) | 25.81 | **21.75** | 22.27 |
| 10 ladders | 18.92 (6 sides) | 22.28 | **16.33** | 16.72 |
| 10 snakes | 35.90 (22 sides) | 40.36 | 33.35 | **33.05** |
| 10 snakes, 10 ladders | 28.83 (15 sides) | 28.83 | **26.91** | 27.44 |
| 20 snakes, 20 ladders | **31.87** (16 sides) | 31.98 | 35.82 | 36.71 |

Bold marks the lowest value in each row.

**Corrected conclusion**

> On the original board, the 69-sided harmonic die gives the shortest expected
> game of all dice studied, at 21.755 turns. The best uniform die has 15 sides
> and needs 25.81 turns. No single die is best on every board. The best uniform
> die depends on the snakes and ladders, and on boards with many of both, a
> uniform die of about 15 sides beats the harmonic dice tested.
