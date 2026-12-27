import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
R = json.load(open("random.json")); S = json.load(open("single.json"))
C = dict(u6="#257de0", u15="#f47230", h100="#00b894", u100="#f2a600", pair="#ee7fac", u11="#008a17", h69="#6a4ce2")
N = dict(u6="uniform, 6 sides", u15="uniform, 15 sides", h100="harmonic, 100 sides", u100="uniform, 100 sides", pair="pair (1–6 plus 0–5)", u11="uniform, 11 sides", h69="harmonic, 69 sides")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#aaa", "axes.labelcolor": "#666", "xtick.color": "#666", "ytick.color": "#666", "text.color": "#191919", "axes.grid": True, "grid.color": "#e8e8e8", "axes.axisbelow": True, "legend.frameon": False, "savefig.dpi": 150, "lines.linewidth": 2, "lines.markersize": 5})
def new(w=7.2, h=4.1, n=1, **k): return plt.subplots(1, n, figsize=(w, h), layout="constrained", **k)
def save(f, n): f.savefig(f"../figures/{n}.png"); plt.close(f)
def ser(nm, d, key="mean"):
    ks = sorted(R[nm], key=int); return [int(k) for k in ks], np.array([R[nm][k][d][key] for k in ks])
def ints(ax, m, s): ax.set_xticks([1, *range(s, m + 1, s)])
SL = [[1,38],[4,14],[9,31],[21,42],[28,84],[36,44],[51,67],[71,91],[80,100],[16,6],[47,26],[49,11],[56,53],[62,19],[64,60],[87,24],[93,73],[95,75],[98,78]]
def board(ax, n, sl, fs):
    def xy(q): r, c = divmod(q - 1, n); return (n - 1 - c if r % 2 else c) + .5, r + .5
    for q in range(1, n * n + 1):
        x, y = xy(q); ax.add_patch(Rectangle((x - .5, y - .5), 1, 1, fc="#f3f6fa" if q % 2 else "#fff", ec="#ddd", lw=.6)); ax.text(x - .44, y + .42, q, fontsize=fs, va="top", color="#666")
    for a, b in sl:
        (x, y), (u, v) = xy(a), xy(b)
        if b > a: ax.annotate("", (u, v), (x, y), arrowprops=dict(arrowstyle="-|>", color="#257de0", lw=2, shrinkA=2, shrinkB=2))
        else: ax.annotate("", (u, v), (x, y), arrowprops=dict(arrowstyle="-|>", color="#f47230", lw=2, ls=(0, (4, 1.5)), shrinkA=2, shrinkB=2, connectionstyle="arc3,rad=.12"))
    ax.set(xlim=(-.02, n + .02), ylim=(-.02, n + .02), aspect="equal"); ax.axis("off")
    ax.plot([], [], color="#257de0", label="ladder"); ax.plot([], [], color="#f47230", ls="--", label="snake"); ax.legend(loc="upper center", bbox_to_anchor=(.5, 0), ncol=2)
f, a = new(6.4, 6.8); board(a, 10, SL, 7); save(f, "01-original-board")
f, a = new(3.8, 4.2); board(a, 4, [[4, 13], [6, 3], [14, 7]], 9); save(f, "02-demo-board")
# dice distributions
f, ax = new(8.6, 3.4, 2)
two = [(6 - abs(t - 7)) / 36 for t in range(2, 13)]
for a, xs, lab, col in ((ax[0], range(1, 12), "Pair with one die 0–5 (jump 1 to 11)", C["pair"]), (ax[1], range(2, 13), "Ordinary pair of dice (jump 2 to 12)", "#f47230")):
    a.bar(xs, two, color=col, width=.8); a.set_xticks(list(xs)); a.set_xlabel("jump"); a.set_title(lab, fontsize=10); a.grid(axis="x", visible=False); a.set_ylim(0, .19)
ax[0].set_ylabel("probability"); save(f, "03-pair-distribution")
f, a = new(7.2, 3.5); h = 1 / np.arange(1, 17); h /= h.sum(); a.bar(range(1, 17), h, color=C["h100"], width=.8, label="harmonic, 16 sides"); a.axhline(1 / 16, color="#666", ls="--", lw=1.6, label="uniform, 16 sides (0.0625)"); a.set_xticks(range(1, 17)); a.set(xlabel="jump", ylabel="probability"); a.grid(axis="x", visible=False); a.legend(); save(f, "04-harmonic-distribution")
# simulation against Markov
for tag, base, col, name in (("u", "u_orig", C["u6"], "05-uniform-simulation"), ("h", "h_orig", C["h100"], "18-harmonic-simulation")):
    f, a = new(); xs = list(range(2, 101)); a.plot(xs, [S[base][str(n)] for n in xs], color=col, label="Markov chain (exact)")
    ks = sorted(S["sim_" + tag], key=int); a.errorbar([int(k) for k in ks], [S["sim_" + tag][k][0] for k in ks], yerr=[1.96 * S["sim_" + tag][k][1] for k in ks], fmt="o", color="#191919", ms=4, lw=1, label="simulation, 10,000 games per point"); a.set(xlabel="sides of the die", ylabel="average length (turns)", ylim=(0, None)); a.legend(); save(f, name)
f, a = new(7.2, 3.6); p = np.diff(np.r_[0, S["cdf6"]])[:150]; a.bar(range(1, 151), p, color=C["u6"], width=.85); a.axvline(39.23, color="#191919", ls="--", lw=1.4); a.text(40.5, p.max() * .97, "mean 39.2"); a.axvline(32, color="#666", ls=":", lw=1.6); a.text(31, p.max() * 1.05, "median 32", ha="right", color="#666"); a.set(xlabel="turns to finish", ylabel="probability", ylim=(0, p.max() * 1.13)); a.grid(axis="x", visible=False); save(f, "06-length-distribution")
# snakes only
f, ax = new(9.4, 4, 2)
k, m = ser("S", "u6"); _, md = ser("S", "u6", "median"); _, st = ser("S", "u6", "stuck")
ax[0].semilogy(k, m, "o-", color=C["u6"], label="mean of finishable boards"); ax[0].semilogy(k, md, "s--", color="#191919", ms=4, lw=1.5, label="median of all boards"); ax[0].set(xlabel="number of snakes", ylabel="average length (turns, log scale)"); ax[0].legend(); ints(ax[0], 30, 5)
ax[1].bar(k, st / 10, color=C["u6"], width=.8); ax[1].set(xlabel="number of snakes", ylabel="boards that cannot be finished (%)"); ax[1].grid(axis="x", visible=False); ints(ax[1], 30, 5); save(f, "07-snakes-only")
# fixed lengths
f, ax = new(10.6, 3.9, 3)
for a, nm, lim, t in ((ax[0], "S", 20, "Snakes only (log scale)"), (ax[1], "L", 20, "Ladders only"), (ax[2], "SL", 17, "Equal numbers of both")):
    for suf, col, lab, mk in (("", C["u6"], "random length", "o"), ("10", C["u15"], "length 10", "s"), ("5", C["h100"], "length 5", "^")):
        k, m = ser(nm + suf, "u6"); a.plot(k[:lim], m[:lim], mk + "-", color=col, label=lab, ms=4)
    a.set_title(t, fontsize=10); a.set_xlabel("number of each"); ints(a, lim, 5)
ax[0].set_yscale("log"); ax[0].set_ylabel("mean length (turns)"); ax[0].legend(); save(f, "08-fixed-length")
f, a = new(); k, m = ser("SL", "u6"); _, se = ser("SL", "u6", "se"); _, md = ser("SL", "u6", "median"); _, q1 = ser("SL", "u6", "q25"); _, q3 = ser("SL", "u6", "q75")
a.fill_between(k, q1, q3, color="#cce3fd", label="middle half of all boards"); a.errorbar(k, m, yerr=1.96 * se, fmt="o-", color=C["u6"], capsize=3, label="mean with 95% interval"); a.plot(k, md, "s--", color="#191919", ms=4, lw=1.5, label="median"); a.set(xlabel="number of snakes and number of ladders", ylabel="average length (turns)", ylim=(0, 72)); ints(a, 21, 5); a.legend(loc="lower left"); save(f, "09-equal-numbers")
def cmp(nm, ds, name, xl, log=False, lim=None, h=4.1, yl=0):
    f, a = new(7.2, h)
    for d, mk in zip(ds, "os^Dv"):
        k, m = ser(nm, d); a.plot(k[:lim], m[:lim], mk + "-", color=C[d], label=N[d], ms=4)
    if log: a.set_yscale("log")
    else: a.set_ylim(yl, a.get_ylim()[1] * 1.02)
    a.set(xlabel=xl, ylabel="mean length (turns" + (", log scale)" if log else ")")); ints(a, k[:lim][-1], 5); a.legend(loc="upper center", bbox_to_anchor=(.5, -.16), ncol=3 if len(ds) != 4 else 2); save(f, name)
e, s, l = "number of snakes and number of ladders", "number of snakes", "number of ladders"
f, ax = new(10.6, 4.1, 3)
for a, nm, t in ((ax[0], "SL", "Equal numbers of both"), (ax[1], "S", "Snakes only (log scale)"), (ax[2], "L", "Ladders only")):
    for d, mk in zip(("u6", "u15", "u100"), "os^"):
        k, m = ser(nm, d); a.plot(k, m, mk + "-", color=C[d], label=N[d], ms=3.5)
    a.set_title(t, fontsize=10); a.set_xlabel("number of each"); ints(a, k[-1], 5)
    if nm == "S": a.set_yscale("log")
    else: a.set_ylim(0, 108)
ax[0].set_ylabel("mean length (turns)"); f.legend(*ax[0].get_legend_handles_labels(), loc="outside lower center", ncol=3); save(f, "10-die-size")
f, a = new(); k, m = ser("SL", "u6"); a.plot(k, m, "o-", color=C["u6"], label="land exactly on 100"); k, m2 = ser("SL", "over6"); a.plot(k, m2, "s-", color=C["u15"], label="reach 100 or pass it"); a.set(xlabel=e, ylabel="mean length (turns)", ylim=(0, 60)); ints(a, 21, 5); a.legend(loc="lower right"); save(f, "11-finish-rule")
f, ax = new(10.6, 4.1, 3)
for a, nm, t in ((ax[0], "SL", "Equal numbers of both"), (ax[1], "S", "Snakes only (log scale)"), (ax[2], "L", "Ladders only")):
    for d, mk in zip(("u6", "pair", "u11"), "osv"):
        k, m = ser(nm, d); a.plot(k, m, mk + "-", color=C[d], label=N[d], ms=3.5)
    a.set_title(t, fontsize=10); a.set_xlabel("number of each"); ints(a, k[-1], 5)
    if nm == "S": a.set_yscale("log")
    else: a.set_ylim(0, 60 if nm == "SL" else 42)
ax[0].set_ylabel("mean length (turns)"); f.legend(*ax[0].get_legend_handles_labels(), loc="outside lower center", ncol=3); save(f, "12-pair-of-dice")
f, ax = new(9.4, 4.1, 2, sharey=True); xs = list(range(2, 101))
for a, t, u, h, bu, bh in ((ax[0], "Original board", "u_orig", "h_orig", 15, 69), (ax[1], "Board without snakes or ladders", "u_empty", "h_empty", 13, 76)):
    U, H = [S[u][str(n)] for n in xs], [S[h][str(n)] for n in xs]; a.plot(xs, U, color=C["u6"], label="uniform die"); a.plot(xs, H, color=C["h100"], label="harmonic die")
    for b, V in ((bu, U), (bh, H)): a.plot(b, V[b - 2], "o", color="#191919", ms=6); a.annotate(f"{b} sides: {V[b-2]:.2f}", (b, V[b - 2]), (4 if b < 20 else 0, -34 if b < 20 else -16), textcoords="offset points", ha="left" if b < 20 else "center", fontsize=9)
    a.set_title(t, fontsize=10); a.set_xlabel("sides of the die"); a.set_ylim(0, 105)
ax[0].set_ylabel("average length (turns)"); ax[0].legend(loc="upper left"); save(f, "13-harmonic-against-uniform")
cmp("SL", ("u15", "h100", "h69"), "14-harmonic-random-boards", e)
f, ax = new(9.4, 4.1, 2)
for a, nm, t in ((ax[0], "S", "Snakes only"), (ax[1], "L", "Ladders only")):
    for d, mk in zip(("u15", "h100", "u100", "h69"), "os^D"):
        k, m = ser(nm, d); a.plot(k, m, mk + "-", color=C[d], label=N[d], ms=3.5)
    a.set_title(t, fontsize=10); a.set_xlabel(s if nm == "S" else l); ints(a, 30, 5); a.set_ylim(0, 200 if nm == "S" else 105)
ax[0].set_ylabel("mean length (turns)"); ax[0].text(22.2, 187, "uniform 15 leaves\nthe chart", fontsize=8, color="#666", ha="right", va="center"); f.legend(*ax[0].get_legend_handles_labels(), loc="outside lower center", ncol=4); save(f, "15-harmonic-snakes-ladders-only")
f, a = new(9, 3.6); v = np.array(S["visits100"]); a.bar(range(100), v, color=C["h100"], width=.8)
for q in (0, 78, 91, 97, 99): a.text(q - (1.2 if q in (97, 91) else 0), v[q] + .03, q, ha="center", fontsize=8)
a.set(xlabel="square", ylabel="expected turns spent on the square", xlim=(-1.5, 100.5)); a.grid(axis="x", visible=False); save(f, "16-square-visits")
f, ax = new(9.4, 3.8, 2, sharey=True)
for a, key, t, xl, good in ((ax[0], "posL", "Extra ladder of length 10", "square where the ladder ends", 1), (ax[1], "posS", "Extra snake of length 10", "square where the snake starts", -1)):
    ks = [int(x) for x in S[key]]; vs = np.array(list(S[key].values())); a.bar(ks, vs, width=.85, color=np.where(vs > 0, "#f47230", "#257de0")); a.axhline(0, color="#666", lw=1); a.set_title(t, fontsize=10); a.set_xlabel(xl); a.grid(axis="x", visible=False); a.set_xlim(9, 101)
ax[0].set_ylabel("change in average length (turns)"); ax[1].bar([0], [0], color="#f47230", label="longer game"); ax[1].bar([0], [0], color="#257de0", label="shorter game"); ax[1].legend(loc="upper left"); save(f, "17-position")

Z = json.load(open("stats.json"))
f, ax = new(9.4, 4.1, 2)
for d, ls in (("u6", "-"), ("u15", "--"), ("h69", "-.")): ax[0].plot(range(1, 101), Z["pmf"][d][:100], color=C[d], ls=ls, label=N[d])
ax[0].set(xlabel="turns to finish", ylabel="probability", ylim=(0, None)); ax[0].legend()
for k, col, lab, b in (("u", C["u6"], "uniform die", 11), ("h", C["h100"], "harmonic die", 47)):
    ax[1].plot(range(2, 101), [Z[k][str(n)] for n in range(2, 101)], color=col, label=lab); v = Z[k][str(b)]; ax[1].plot(b, v, "o", color="#191919", ms=6); ax[1].annotate(f"{b} sides: {v:.1f}", (b, v), (0, -17), textcoords="offset points", ha="center", fontsize=9)
ax[1].set(xlabel="sides of the die", ylabel="standard deviation (turns)", ylim=(0, 100)); ax[1].legend(loc="upper center"); save(f, "19-spread-by-die")
f, a = new(8.6, 4.4)
for j, d in enumerate(("u6", "u15", "h69")):
    st = [dict(med=z["median"], q1=z["q1"], q3=z["q3"], whislo=z["p5"], whishi=z["p95"], mean=z["mean"], fliers=[]) for k in ("1", "5", "10", "15", "20") for z in [Z["boards"]["SL"][k][d]]]
    a.bxp(st, positions=[i + (j - 1) * .26 for i in range(5)], widths=.2, showfliers=False, showmeans=True, patch_artist=True, boxprops=dict(facecolor=C[d], edgecolor=C[d], lw=.8), medianprops=dict(color="#191919", lw=1.6), meanprops=dict(marker="x", markeredgecolor="#fff", markeredgewidth=1.6, markersize=6), whiskerprops=dict(color="#666"), capprops=dict(color="#666"), manage_ticks=False)
    a.bar([0], [0], color=C[d], label=N[d])
a.set_xticks(range(5), ["1", "5", "10", "15", "20"]); a.grid(axis="x", visible=False); a.set(xlabel="number of snakes and number of ladders", ylabel="expected length of a board (turns)", ylim=(0, None)); a.legend(loc="upper left"); save(f, "20-spread-between-boards")
from matplotlib.patches import FancyArrowPatch, Circle, Arc
f, a = new(9.6, 5.0); a.grid(False); a.axis("off"); a.set(xlim=(-.95, 10.95), ylim=(-2.75, 2.75), aspect="equal")
BL, OR, GR, rr = "#257de0", "#d9581a", "#666666", .27
def arc(i, j, up, col, lw=1.3):
    d = abs(j - i); h = (.34 + .47 * (d - 1)) if up else .62; s = 1 if up else -1
    t0 = np.pi - .32 / d ** .5 if up else .3; t1 = .32 / d ** .5 if up else np.pi - .3
    t = np.linspace(t0, t1, 60); c, w = (i + j) / 2, d / 2 - (.05 if up else .08)
    x, y = c + w * np.cos(t), s * (.2 + h * np.sin(t) * 1.15)
    a.plot(x[:-3], y[:-3], color=col, lw=lw, solid_capstyle="round", zorder=1)
    a.annotate("", (x[-1], y[-1]), (x[-5], y[-5]), arrowprops=dict(arrowstyle="-|>", color=col, lw=lw, mutation_scale=9, shrinkA=0, shrinkB=0), zorder=2)
def lab(x, y, s, col): a.text(x, y, s, color=col, fontsize=8.5, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=.8), zorder=5)
for i in range(10):
    for k in range(1, 5):
        if i + k <= 10: arc(i, i + k, True, BL)
for i in range(3, 10): arc(i, i - 2, False, OR)
B = -1.75
a.plot([0, 9], [B, B], color=GR, lw=1.3); a.annotate("", (0, -rr), (0, B), arrowprops=dict(arrowstyle="-|>", color=GR, lw=1.3, mutation_scale=10, shrinkA=0, shrinkB=0))
for i in range(1, 10):
    a.plot([i, i], [-rr, B], color=GR, lw=1.1, ls=(0, (3, 2)), zorder=0); a.plot(i, B, "o", color=GR, ms=3)
    lab(i, B + .28, "3/7" if i < 3 else "1/7", "#444")
for x, l in ((0, "3/7"), (10, "1")):
    s = -1 if x == 0 else 1
    a.add_patch(FancyArrowPatch((x + s * .2, .2), (x + s * .2, -.2), connectionstyle=f"arc3,rad={-s * 1.9}", arrowstyle="-|>", mutation_scale=9, color=GR, lw=1.3)); a.text(x + s * .73, .0, l, ha="center", va="center", fontsize=8.5, color="#444")
for i in range(11):
    a.add_patch(Circle((i, 0), rr, fc="#eaf2fc" if i < 10 else "#191919", ec=BL if i < 10 else "#191919", lw=1.4, zorder=4)); a.text(i, 0, i, ha="center", va="center", fontsize=10, color="#191919" if i < 10 else "white", zorder=6)
for c, l in ((BL, "one to four cherries, 1/7 each (into state 10: 1/7 from 6, 2/7 from 7, 3/7 from 8, 4/7 from 9)"), (OR, "bird or dog, 2/7"), (GR, "spilled bucket, 1/7 (from states 1 and 2 together with bird and dog, 3/7)")): a.plot([], [], color=c, label=l)
a.legend(loc="upper center", bbox_to_anchor=(.5, .06), fontsize=8.5, ncol=1); save(f, "21-cherry-o-chain")
