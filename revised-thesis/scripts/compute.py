"""Recompute every experiment of the revised edition. Writes results.json."""
import os, sys, json, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))  # repository root
import numpy as np
from multiprocessing import Pool
from reproduce import boards, uniform, harmonic, SL, length
from simulation import game

def base(p, B=100, over=False):
    P = np.zeros((B + 1, B + 1))
    for i in range(B):
        for k, q in enumerate(p, 1):
            P[i, i + k if i + k <= B else (B if over else i)] += q
    P[B, B] = 1
    return P
pair = np.zeros(11)
for a in range(1, 7):
    for b in range(6): pair[a + b - 1] += 1 / 36
D = {"u6": base(uniform(6)), "u11": base(uniform(11)), "u12": base(uniform(12)), "u15": base(uniform(15)), "u100": base(uniform(100)),
     "pair": base(pair), "over6": base(uniform(6), over=True), "h69": base(harmonic(69)), "h100": base(harmonic(100))}
def fixed(ns, nl, L):
    while True:
        used, out, s, l, tries = set(), [], 0, 0, 0
        while s + l < ns + nl and tries < 20000:
            tries += 1
            a = random.randint(1, 100 - L); b = a + L
            if a in used or b in used: continue
            up = random.random() < .5
            if up and l < nl: out.append([a, b]); l += 1
            elif not up and s < ns and b != 100: out.append([b, a]); s += 1
            else: continue
            used |= {a, b}
        if s + l == ns + nl: return out
def job(a):
    name, n, bs, dice = a
    r = {}
    for d in dice:
        v = np.array([length(D[d], b) for b in bs]); f = v[np.isfinite(v)]
        r[d] = dict(mean=f.mean(), se=f.std(ddof=1) / len(f) ** .5, median=float(np.median(v)), stuck=int(len(v) - len(f)), max=f.max(), q25=float(np.quantile(v,.25,method="lower")), q75=float(np.quantile(v,.75,method="higher")))
    return name, n, r
if __name__ == "__main__":
    random.seed(2026); R = {}
    allv = list(D); jobs = []
    for nm, f, h in (("S", "snakes", 1), ("L", "ladders", 1), ("SL", "ladders_snakes", 2)):
        for k, b in boards(f"list_random_{f}.txt").items():
            jobs.append((nm, k // h, b, allv))
    for L in (5, 10):
        for k in range(1, 21):
            jobs.append((f"S{L}", k, [fixed(k, 0, L) for _ in range(1000)], ["u6"]))
            jobs.append((f"L{L}", k, [fixed(0, k, L) for _ in range(1000)], ["u6"]))
        for k in range(1, 18):
            jobs.append((f"SL{L}", k, [fixed(k, k, L) for _ in range(1000)], ["u6"]))
    with Pool(2) as p:
        for i, (nm, k, r) in enumerate(p.imap_unordered(job, jobs)):
            R.setdefault(nm, {})[k] = r
            if i % 20 == 0: print(i, len(jobs), flush=True)
    json.dump(R, open("random.json", "w")); print("done")
