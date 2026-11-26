"""Regenerate the three figures used in L1-Python-for-Statistics.tex.

Run from this folder:   python make_figures.py
Needs numpy and matplotlib; reads ../../lab/tips.csv.
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BLUE, GOLD, GREEN = "#306998", "#A6802D", "#2F6F5E"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})

rows = list(csv.DictReader(open(os.path.join(HERE, "..", "..", "lab", "tips.csv"))))
bill = np.array([float(r["total_bill"]) for r in rows])
tip = np.array([float(r["tip"]) for r in rows])
day = np.array([r["day"] for r in rows])
pct = 100 * tip / bill

# 1. CLT -----------------------------------------------------------------
rng = np.random.default_rng(1)
xbar = rng.exponential(1.0, size=(10_000, 30)).mean(axis=1)
fig, axes = plt.subplots(1, 2, figsize=(6.2, 2.9))
pop = rng.exponential(1.0, 10_000)
axes[0].hist(pop, bins=50, density=True, color=GOLD, edgecolor="white")
axes[0].set_title("Population: Exp(1)", fontsize=10)
axes[1].hist(xbar, bins=50, density=True, color=BLUE, edgecolor="white")
g = np.linspace(xbar.min(), xbar.max(), 200)
se = 1 / np.sqrt(30)
axes[1].plot(g, np.exp(-0.5 * ((g - 1) / se) ** 2) / (se * np.sqrt(2 * np.pi)), color=GREEN, lw=2,
             label="N(1, 1/30)")
axes[1].set_title(r"Sample means $\bar{X}$, n = 30", fontsize=10)
axes[1].legend(frameon=False, fontsize=8)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "clt.pdf"), bbox_inches="tight")

# 2. Histogram of tip % ----------------------------------------------------
fig, ax = plt.subplots(figsize=(5, 3.2))
ax.hist(pct, bins=30, color=BLUE, edgecolor="white")
ax.axvline(np.median(pct), color=GOLD, ls="--", lw=2, label="median")
ax.set_xlabel("Tip (% of bill)")
ax.set_ylabel("Count")
ax.set_title("Distribution of tip percentage")
ax.legend(frameon=False)
fig.savefig(os.path.join(HERE, "hist.pdf"), bbox_inches="tight")

# 3. Four basic plots --------------------------------------------------------
order = ["Fri", "Sat", "Sun", "Thur"]
fig, axes = plt.subplots(2, 2, figsize=(8, 6))
axes[0, 0].hist(bill, bins=25, color=BLUE, edgecolor="white")
axes[0, 0].set(title="Histogram", xlabel="Total bill ($)")
axes[0, 1].scatter(bill, tip, alpha=0.6, color=BLUE, s=16)
axes[0, 1].set(title="Scatter", xlabel="Total bill ($)", ylabel="Tip ($)")
axes[1, 0].boxplot([pct[day == d] for d in order], tick_labels=order)
axes[1, 0].set(title="Box plot", ylabel="Tip (%)")
counts = [(day == d).sum() for d in ["Sat", "Sun", "Thur", "Fri"]]
axes[1, 1].bar(["Sat", "Sun", "Thur", "Fri"], counts, color=GOLD)
axes[1, 1].set(title="Bar chart", ylabel="Number of bills")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "four.pdf"), bbox_inches="tight")
print("figures written to", HERE)
