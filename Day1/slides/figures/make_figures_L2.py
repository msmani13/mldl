"""Regenerate the figures used in L2-Statistical-Inference.tex.

Run from this folder:   python make_figures_L2.py
Needs numpy, scipy and matplotlib; reads ../../lab/tips.csv.
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
BLUE, GOLD, GREEN, RED, GREY = "#306998", "#A6802D", "#2F6F5E", "#B03A2E", "#7C8296"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})

rows = list(csv.DictReader(open(os.path.join(HERE, "..", "..", "lab", "tips.csv"))))
pct = np.array([100 * float(r["tip"]) / float(r["total_bill"]) for r in rows])


def save(fig, name):
    fig.savefig(os.path.join(HERE, name), bbox_inches="tight")
    plt.close(fig)


# 1. Sampling distribution of the mean for n = 5, 30, 100 (skewed population) ---------
rng = np.random.default_rng(3)
fig, axes = plt.subplots(1, 4, figsize=(10, 2.5), sharey=False)
axes[0].hist(rng.exponential(10, 20_000), bins=np.linspace(0, 60, 61), density=True, color=GOLD)
axes[0].set_xlim(0, 60)
axes[0].set_title("Population: Exp(mean 10)", fontsize=9)
for ax, n in zip(axes[1:], [5, 30, 100]):
    xbar = rng.exponential(10, size=(10_000, n)).mean(axis=1)
    ax.hist(xbar, bins=np.linspace(0, 25, 76), density=True, color=BLUE)
    ax.set_xlim(0, 25)
    ax.set_title(f"$\\bar X$, n = {n}  (SE = {10/np.sqrt(n):.2f})", fontsize=9)
for ax in axes:
    ax.set_yticks([])
fig.tight_layout()
save(fig, "L2_sampling_dist.pdf")

# 2. Coverage of 95% t-intervals -----------------------------------------------------
rng = np.random.default_rng(10)
mu, n, k = 10, 20, 50
X = rng.normal(mu, 3, size=(k, n))
m, s = X.mean(axis=1), X.std(axis=1, ddof=1)
h = stats.t.ppf(0.975, n - 1) * s / np.sqrt(n)
miss = (m - h > mu) | (m + h < mu)
fig, ax = plt.subplots(figsize=(5.2, 3.6))
for i in range(k):
    c = RED if miss[i] else BLUE
    ax.plot([m[i] - h[i], m[i] + h[i]], [i, i], color=c, lw=1.6)
    ax.plot(m[i], i, "o", color=c, ms=3)
ax.axvline(mu, color=GOLD, lw=2, ls="--", label=r"true $\mu$ = 10")
ax.set_yticks([])
ax.set_xlabel("95% confidence interval")
ax.set_title(f"{k} samples: {miss.sum()} intervals miss $\\mu$ (red)", fontsize=10)
ax.legend(frameon=False, loc="lower right")
save(fig, "L2_coverage.pdf")

# 3. p-value as a tail area ------------------------------------------------------------
tobs, df = 2.763, 243
g = np.linspace(-4, 4, 400)
fig, ax = plt.subplots(figsize=(5.2, 2.9))
ax.plot(g, stats.t.pdf(g, df), color=BLUE, lw=2)
for side in (g >= tobs, g <= -tobs):
    ax.fill_between(g[side], stats.t.pdf(g[side], df), color=RED, alpha=0.5)
ax.axvline(tobs, color=RED, lw=1.5)
ax.annotate(f"observed t = {tobs}", (tobs, 0.12), xytext=(1.0, 0.25), fontsize=9,
            arrowprops=dict(arrowstyle="->", color=GREY))
ax.text(-3.9, 0.33, "distribution of T\nif $H_0$ is true", fontsize=9, color=BLUE)
ax.text(2.9, 0.03, "p/2", color=RED, fontsize=9)
ax.text(-3.6, 0.03, "p/2", color=RED, fontsize=9)
ax.set_yticks([])
ax.set_xlabel("t")
save(fig, "L2_pvalue.pdf")

# 4. Type I / Type II error and power --------------------------------------------------
g = np.linspace(-4, 6, 500)
crit = stats.norm.ppf(0.95)
fig, ax = plt.subplots(figsize=(5.4, 2.9))
f0, f1 = stats.norm.pdf(g), stats.norm.pdf(g, 2.5)
ax.plot(g, f0, color=BLUE, lw=2, label="$H_0$ true")
ax.plot(g, f1, color=GREEN, lw=2, label="$H_1$ true")
ax.fill_between(g[g >= crit], f0[g >= crit], color=RED, alpha=0.5, label=r"$\alpha$ = Type I error")
ax.fill_between(g[g <= crit], f1[g <= crit], color=GOLD, alpha=0.45, label=r"$\beta$ = Type II error")
ax.axvline(crit, color="black", lw=1, ls="--")
ax.text(crit + 0.15, 0.43, "reject $H_0$ $\\rightarrow$", fontsize=9, ha="left")
ax.text(crit - 0.15, 0.43, "$\\leftarrow$ do not reject", fontsize=9, ha="right")
ax.set_yticks([])
ax.set_xlabel("test statistic")
ax.set_ylim(0, 0.47)
ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(1.0, 1.0))
save(fig, "L2_errors.pdf")

# 5. Normality check of tip % : histogram + QQ plot ------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(6.4, 2.8))
axes[0].hist(pct, bins=30, color=BLUE, edgecolor="white")
axes[0].set(title="Tip (%)", xlabel="%")
(osm, osr), (slope, icpt, _) = stats.probplot(pct, dist="norm")
axes[1].plot(osm, osr, "o", ms=3, color=BLUE)
axes[1].plot(osm, slope * osm + icpt, color=GOLD, lw=2)
axes[1].set(title="Normal Q-Q plot", xlabel="theoretical quantiles", ylabel="sample quantiles")
fig.tight_layout()
save(fig, "L2_qq.pdf")
print("L2 figures written to", HERE)
