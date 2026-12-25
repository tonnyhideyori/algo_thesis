"""Recompute the numbers in ERRATUM.md.  Usage: python3 reproduce.py

Needs numpy and a full git clone: the thesis's random boards are read
from commit 340682e, because they are no longer in the working tree.
"""
import ast
import math
import os
import random
import subprocess
import sys

import numpy as np

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [ROOT, os.path.join(ROOT, "game"), os.path.join(ROOT, "markov_chain")]
from markov_og import Markov
from simulation import game

BOARD = 100
LIMIT = 10000          # cut-off used in the notebooks
SL = Markov.snakes_ladders


def uniform(n):
    return np.ones(n) / n


def harmonic(n):
    p = 1 / np.arange(1, n + 1)
    return p / p.sum()


def base_matrix(p):
    """Transition matrix without snakes or ladders; an overshoot stays put."""
    P = np.zeros((BOARD + 1, BOARD + 1))
    for i in range(BOARD):
        for k, pk in enumerate(p, 1):
            P[i, i + k if i + k <= BOARD else i] += pk
    P[BOARD, BOARD] = 1
    return P


def length(P, board):
    """Exact expected length from square 0; inf if the game can get stuck."""
    P = P.copy()
    for start, end in board:
        P[:, end] += P[:, start]
        P[:, start] = 0
    A = P > 0
    seen = np.zeros(BOARD + 1, bool)
    seen[0] = True
    while True:
        new = seen | A[seen].any(axis=0)
        if (new == seen).all():
            break
        seen = new
    wins = np.zeros(BOARD + 1, bool)
    wins[BOARD] = True
    while True:
        new = wins | A[:, wins].any(axis=1)
        if (new == wins).all():
            break
        wins = new
    if (seen & ~wins).any():
        return math.inf
    r = np.flatnonzero(seen[:BOARD])
    return np.linalg.solve(np.eye(len(r)) - P[np.ix_(r, r)], np.ones(len(r)))[0]


def boards(name):
    text = subprocess.run(["git", "show", "340682e:" + name], cwd=ROOT,
                          capture_output=True, text=True, check=True).stdout
    by_size = {}
    for line in text.splitlines():
        b = ast.literal_eval(line)
        by_size.setdefault(len(b), []).append(b)
    return by_size


def part1():
    print("1. Harmonic die, original board: simulation against Markov chain")
    random.seed(2021)
    runs = 100000
    for n in (6, 8, 15, 41, 69, 100):
        g = game(n, SL)
        x = np.array([g.simuharmonic()[0] for _ in range(runs)])
        m = Markov(n, BOARD)
        exact = m.fundamental_form(m.snake_ladder(m.transition_harmonic(), SL))
        assert abs(exact - length(base_matrix(harmonic(n)), SL)) < 1e-8
        print(f"  {n:3d} sides  simulation {x.mean():7.3f} +/- {x.std()/runs**.5:.3f}   Markov {exact:7.3f}")


def part2():
    P = base_matrix(uniform(6))
    for title, name, half in (("snakes only", "list_random_snakes.txt", 1),
                              ("equal snakes and ladders", "list_random_ladders_snakes.txt", 2)):
        print(f"2. 6-sided die, {title}, 1000 boards per row")
        print("    n  dropped  unwinnable  filtered mean  finite mean (s.e.)   median")
        for size, bs in sorted(boards(name).items()):
            v = np.array([length(P, b) for b in bs])
            keep, fin = v[v < LIMIT], v[np.isfinite(v)]
            print(f"  {size//half:3d}  {len(v)-len(keep):7d}  {len(v)-len(fin):10d}  {keep.mean():13.1f}"
                  f"  {fin.mean():11.1f} ({fin.std(ddof=1)/len(fin)**.5:.1f})  {np.median(v):7.1f}", flush=True)


def part3():
    print("3. Best uniform die (2-40 sides) against harmonic dice, mean over 1000 boards")
    s, l, sl = (boards(f"list_random_{x}.txt") for x in ("snakes", "ladders", "ladders_snakes"))
    cases = [("original board", [SL]), ("10 ladders", l[10]), ("10 snakes", s[10]),
             ("10 snakes + 10 ladders", sl[20]), ("20 snakes + 20 ladders", sl[40])]
    U = {n: base_matrix(uniform(n)) for n in range(2, 41)}
    H = {n: base_matrix(harmonic(n)) for n in (69, 100)}
    for title, bs in cases:
        u = {n: np.mean([length(P, b) for b in bs]) for n, P in U.items()}
        h = {n: np.mean([length(P, b) for b in bs]) for n, P in H.items()}
        best = min(u, key=u.get)
        print(f"  {title:23s} best uniform {best:2d} sides {u[best]:6.2f} | uniform 6 {u[6]:6.2f}"
              f" | uniform 15 {u[15]:6.2f} | harmonic 69 {h[69]:6.2f} | harmonic 100 {h[100]:6.2f}", flush=True)


if __name__ == "__main__":
    part1()
    part2()
    part3()
