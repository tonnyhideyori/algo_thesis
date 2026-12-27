"""Deterministic results on the original, empty and demo boards."""
import json, math, random
from compute import *
S = {}
def E0(p, sl=(), B=100, over=False):
    P = base(p, B, over)
    if B == 100: return float(length(P, sl))
    for s, e in sl: P[:, e] += P[:, s]; P[:, s] = 0
    return float(np.linalg.solve(np.eye(B) - P[:B, :B], np.ones(B))[0])
S["u_orig"] = {n: E0(uniform(n), SL) for n in range(2, 101)}
S["h_orig"] = {n: E0(harmonic(n), SL) for n in range(2, 101)}
S["u_empty"] = {n: E0(uniform(n)) for n in range(2, 101)}
S["h_empty"] = {n: E0(harmonic(n)) for n in range(2, 101)}
for k in list(S): print(k, min((v, n) for n, v in S[k].items()))
print("over 6", E0(uniform(6), SL, over=True), "pair", E0(pair, SL), "pair empty", E0(pair), "u11", S["u_orig"][11], S["u_empty"][11], "u12", S["u_orig"][12], "u6 empty", S["u_empty"][6], "over empty", E0(uniform(6), over=True), "h69 h100 empty", S["h_empty"][69], S["h_empty"][100])
for a in ([29, 27], [81, 91], [23, 33], [92, 82], [22, 12], [99, 89], [48, 38]):
    print("add", a, round(E0(uniform(6), SL + [a]), 2))
# position scan
heads = {s for s, _ in SL}; Lad, Sna = {}, {}
for a in range(1, 91):
    if a in heads or a + 10 in heads: continue
    Lad[a + 10] = E0(uniform(6), SL + [[a, a + 10]]) - S["u_orig"][6]
for h in range(11, 100):
    if h in heads or h - 10 in heads: continue
    Sna[h] = E0(uniform(6), SL + [[h, h - 10]]) - S["u_orig"][6]
S["posL"], S["posS"] = Lad, Sna
print("ladder top >=90", np.mean([v for k, v in Lad.items() if k >= 90]), "below", np.mean([v for k, v in Lad.items() if k < 90]), sorted((round(v, 2), k - 10, k) for k, v in Lad.items())[:6], sorted((round(v, 2), k - 10, k) for k, v in Lad.items())[-4:], "n longer", sum(v > 0 for v in Lad.values()), len(Lad))
print("snake head>=90", np.mean([v for k, v in Sna.items() if k >= 90]), "below", np.mean([v for k, v in Sna.items() if k < 90]), sorted((round(v, 2), k, k - 10) for k, v in Sna.items())[-8:], "n shorter", sum(v < 0 for v in Sna.values()), len(Sna), sorted((round(v,2),k) for k,v in Sna.items())[:3])
# visits
def visits(p):
    P = base(p)
    for s, e in SL: P[:, e] += P[:, s]; P[:, s] = 0
    return np.linalg.inv(np.eye(100) - P[:100, :100])[0]
for n in (100, 69):
    v = visits(harmonic(n)); S[f"visits{n}"] = v.tolist(); o = [i for i in np.argsort(-v) if i not in heads]
    print("visits", n, [(int(i), round(v[i], 3)) for i in o[:6]], "least", [(int(i), round(v[i], 4)) for i in o[-6:]], v.sum())
v=visits(uniform(6)); S["visits6"]=v.tolist(); o=[i for i in np.argsort(-v) if i not in heads]; print("visits u6",[(int(i), round(v[i], 3)) for i in o[:6]])
# student and demo and cherry
Q = np.array([[0, 1, 0, 0], [0, 0, .3, .7], [0, .2, 0, .8], [0, .05, .15, 0]]); N = np.linalg.inv(np.eye(4) - Q); print("student\n", N.round(3), N.sum(1).round(3))
random.seed(1); tot = 0
for _ in range(100000):
    s = 0
    while s < 4: s = random.choices(range(5), [*Q[s], .8 if s == 3 else 0])[0]; tot += 1
print("student sim", tot / 1e5)
P = base(uniform(4), 16); sl = [[6, 3], [14, 7], [4, 13]]; np.savetxt("demoP.txt", P, fmt="%.2f")
for s, e in sl: P[:, e] += P[:, s]; P[:, s] = 0
np.savetxt("demoPs.txt", P, fmt="%.2f"); T = np.linalg.solve(np.eye(16) - P[:16, :16], np.ones(16)); print("demo T", T.round(3))
print("demo over", E0(uniform(4), sl, 16, True))
p4 = np.zeros(7)
for a in range(1, 5):
    for b in range(4): p4[a + b - 1] += 1 / 16
print("demo pair 0..", E0(p4, sl, 16), "demo harm16", E0(harmonic(16), sl, 16), "harm4", E0(harmonic(4), sl, 16), "u16", E0(uniform(16), sl, 16), harmonic(16).round(3), harmonic(4).round(2))
# demo two dice, absorbing at 16 or 17
p2 = np.zeros(9)
for a in range(1, 5):
    for b in range(1, 5): p2[a + b] += 1 / 16
P = np.zeros((18, 18))
for i in range(16):
    for t in range(2, 9): P[i, i + t if i + t <= 17 else i] += p2[t]
for s, e in sl: P[:, e] += P[:, s]; P[:, s] = 0
print("demo two dice 16/17", np.linalg.solve(np.eye(16) - P[:16, :16], np.ones(16))[0])
C = np.zeros((11, 11))
for i in range(10):
    for k in range(1, 5): C[i, min(10, i + k)] += 1 / 7
    C[i, max(0, i - 2)] += 2 / 7; C[i, 0] += 1 / 7
print("cherry", np.linalg.solve(np.eye(10) - C[:10, :10], np.ones(10))[0]); print((C * 7).round().astype(int))
print("ladders", E0(uniform(6), [[1, 95], [2, 96], [3, 97], [4, 98], [5, 99], [6, 100]]), E0(uniform(6), [[1, 94], [2, 95], [3, 96], [4, 97], [5, 98], [6, 93], [99, 100]]))
# n, n-1
print("n n-1", max(abs(E0(f(100), SL) - E0(f(99), SL)) for f in (uniform, harmonic)))
# best harmonic die against board size, empty board
S["scale"] = {}
for B in (25, 50, 100, 200, 400):
    P0 = None; best = (1e9, 0); step = 1 if B <= 100 else (2 if B == 200 else 4)
    for n in range(2, B + 1, step):
        if n < .45 * B: continue
        e = E0(harmonic(n), (), B)
        if e < best[0]: best = (e, n)
    f = E0(harmonic(B), (), B); u = min((E0(uniform(n), (), B), n) for n in range(2, int(8 + 1.5 * B ** .5) + 4))
    S["scale"][B] = [best[1], best[0], f, *u[::-1]]; print("scale", B, S["scale"][B], "full/H^2", f / sum(1 / k for k in range(1, B + 1)) ** 2, flush=True)
# simulations
random.seed(2021)
def sim(n, runs, harm):
    g = game(n, SL); f = g.simuharmonic if harm else g.gamesimulation
    x = np.array([f()[0] for _ in range(runs)]); return [float(x.mean()), float(x.std() / runs ** .5)]
S["sim_u"] = {n: sim(n, 10000, False) for n in list(range(2, 20)) + list(range(20, 101, 5))}
S["sim_h"] = {n: sim(n, 10000, True) for n in list(range(2, 20)) + list(range(20, 101, 5))}
z = [(S[a][n][0] - S[b][n]) / S[a][n][1] for a, b in (("sim_u", "u_orig"), ("sim_h", "h_orig")) for n in S[a]]; print("max |z|", max(map(abs, z)), "n", len(z))
print("u6 sim 100k", sim(6, 100000, False))
# distribution of game length on the original board
P = base(uniform(6))
for s, e in SL: P[:, e] += P[:, s]; P[:, s] = 0
x = np.zeros(101); x[0] = 1; c = []
for t in range(400): x = x @ P; c.append(x[100])
c = np.array(c); S["cdf6"] = c.tolist(); print("median", np.argmax(c >= .5) + 1, "min", np.argmax(c > 0) + 1, "90%", np.argmax(c >= .9) + 1, "sd", )
pm = np.diff(np.r_[0, c]); t = np.arange(1, 401); m = (pm * t).sum(); print("mean", m, "sd", ((pm * (t - m) ** 2).sum()) ** .5, "mode", pm.argmax() + 1)
json.dump(S, open("single.json", "w"))
