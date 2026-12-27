"""Central tendency and spread of the game length. Writes stats.json."""
import json
import random
from multiprocessing import Pool
from compute import *


def with_lines(P, lines):
    P = P.copy()
    for s, e in lines:
        P[:, e] += P[:, s]
        P[:, s] = 0
        P[s, :] = 0
    return P


def moments(P, lines=()):
    """Mean and variance of the number of turns from square 0 (inf if the game can get stuck)."""
    if not math.isfinite(length(P, lines)):
        return math.inf, math.inf
    P = with_lines(P, lines)
    seen = np.zeros(len(P), bool)
    seen[0] = True
    while True:
        new = seen | (P[seen] > 0).any(axis=0)
        if (new == seen).all():
            break
        seen = new
    r = np.flatnonzero(seen[:-1])
    Q = P[np.ix_(r, r)]
    A = np.eye(len(r)) - Q
    t = np.linalg.solve(A, np.ones(len(r)))
    m2 = np.linalg.solve(A, 1 + 2 * Q @ t)
    return t[0], m2[0] - t[0] ** 2


def distribution(P, lines=(), eps=1e-13):
    P = with_lines(P, lines)
    x = np.zeros(len(P))
    x[0] = 1
    c = [0.0]
    while 1 - c[-1] > eps and len(c) < 60000:
        x = x @ P
        c.append(x[-1])
    return np.diff(c)                      # probability of 1, 2, 3, ... turns


def describe(P, lines=()):
    m, v = moments(P, lines)
    p = distribution(P, lines)
    c = np.cumsum(p)
    t = np.arange(1, len(p) + 1)
    assert abs((p * t).sum() - m) < 1e-6 * m and abs((p * t * t).sum() - m * m - v) < 1e-5 * v
    q = lambda a: int(np.argmax(c >= a - 1e-12)) + 1
    return dict(mean=m, median=q(.5), mode=int(p.argmax()) + 1, var=v, sd=v ** .5, cv=v ** .5 / m,
                q1=q(.25), q3=q(.75), p90=q(.9), p99=q(.99), shortest=int(np.argmax(p > 0)) + 1,
                skew=((p * (t - m) ** 3).sum()) / v ** 1.5)


def boardjob(a):
    kind, k, d, bs = a
    mv = np.array([moments(D[d], b) for b in bs])
    f = mv[np.isfinite(mv[:, 0])]
    m = f[:, 0]
    within, between = f[:, 1].mean(), m.var()
    return kind, k, d, dict(mean=m.mean(), median=float(np.median(mv[:, 0])), sd=m.std(ddof=1), var=m.var(ddof=1),
        q1=float(np.quantile(mv[:, 0], .25, method="lower")), q3=float(np.quantile(mv[:, 0], .75, method="higher")),
        p5=float(np.quantile(mv[:, 0], .05, method="lower")), p95=float(np.quantile(mv[:, 0], .95, method="higher")), min=m.min(), max=m.max(), within_sd=float(np.median(f[:, 1] ** .5)), total_sd=(within + between) ** .5, share=between / (within + between))


if __name__ == "__main__":
    out = {"orig": {k: describe(D[k], SL) for k in ("u6", "over6", "pair", "u11", "u15", "u100", "h69", "h100")},
           "empty": {k: describe(D[k]) for k in ("u6", "u15", "u100", "h69", "h100")}, "u": {}, "h": {}}
    for n in range(2, 101):
        for s, f in (("u", uniform), ("h", harmonic)):
            out[s][n] = moments(base(f(n)), SL)[1] ** .5
    out["pmf"] = {k: distribution(D[k], SL)[:150].tolist() for k in ("u6", "u15", "h69")}
    jobs = []
    for kind, name, half in (("SL", "ladders_snakes", 2), ("S", "snakes", 1), ("L", "ladders", 1)):
        B = boards(f"list_random_{name}.txt")
        for k in (1, 5, 10, 15, 20):
            jobs += [(kind, k, d, B[k * half]) for d in ("u6", "u15", "h69")]
    out["boards"] = {}
    with Pool(2) as p:
        for kind, k, d, r in p.imap(boardjob, jobs):
            out["boards"].setdefault(kind, {}).setdefault(str(k), {})[d] = r
    random.seed(2026)
    out["sim"] = {}
    for n, harm, key in ((6, 0, "u6"), (15, 0, "u15"), (69, 1, "h69")):
        g = game(n, SL)
        x = np.array([(g.simuharmonic if harm else g.gamesimulation)()[0] for _ in range(100000)])
        out["sim"][key] = dict(mean=x.mean(), sd=x.std(ddof=1), median=float(np.median(x)))
    json.dump(out, open("stats.json", "w"))
    for s in ("orig", "empty"):
        for k, v in out[s].items():
            print(s, k, {a: round(b, 2) for a, b in v.items()})
    for s in ("u", "h"):
        print("smallest sd", s, min((v, n) for n, v in out[s].items()), "n=99,100", out[s][99], out[s][100])
    for kind, x in out["boards"].items():
        for k, y in x.items():
            for d, r in y.items():
                print(kind, k, d, {a: round(b, 2) for a, b in r.items()})
    print(out["sim"])
