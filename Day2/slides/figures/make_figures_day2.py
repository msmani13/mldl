"""Figures for L3 (statistical learning) and L4 (linear regression, trees).
Run from this folder: python make_figures_day2.py   (numpy, pandas, matplotlib, scikit-learn)
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.datasets import load_diabetes, load_breast_cancer
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.tree import DecisionTreeRegressor, DecisionTreeClassifier

HERE = os.path.dirname(os.path.abspath(__file__))
BLUE, GOLD, GREEN, RED, GREY = "#306998", "#A6802D", "#2F6F5E", "#B03A2E", "#7C8296"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
TIPS = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
local = os.path.join(HERE, "..", "..", "..", "Day1", "lab", "tips.csv")
tips = pd.read_csv(local if os.path.exists(local) else TIPS)


def save(fig, name):
    fig.savefig(os.path.join(HERE, name), bbox_inches="tight")
    plt.close(fig)


# ---- L3: polynomial fits -------------------------------------------------------
rng = np.random.default_rng(0)
x = np.sort(rng.uniform(0, 1, 30)); y = np.sin(2 * np.pi * x) + rng.normal(0, 0.3, 30)
xt = rng.uniform(0, 1, 1000); yt = np.sin(2 * np.pi * xt) + rng.normal(0, 0.3, 1000)
X, Xt, grid = x.reshape(-1, 1), xt.reshape(-1, 1), np.linspace(0, 1, 300).reshape(-1, 1)
fig, axes = plt.subplots(1, 3, figsize=(10, 2.8), sharey=True)
for ax, d, lab in zip(axes, [1, 3, 15], ["underfit", "good fit", "overfit"]):
    m = make_pipeline(PolynomialFeatures(d), LinearRegression()).fit(X, y)
    ax.scatter(x, y, color=BLUE, s=18)
    ax.plot(grid, np.sin(2 * np.pi * grid), color=GREY, ls="--", lw=1)
    ax.plot(grid, np.clip(m.predict(grid), -2, 2), color=GOLD, lw=2)
    tr, te = mean_squared_error(y, m.predict(X)), mean_squared_error(yt, m.predict(Xt))
    ax.set_title(f"degree {d}: {lab}\ntrain MSE {tr:.3f}, test MSE {te:.3f}", fontsize=9)
    ax.set_ylim(-2, 2)
save(fig, "L3_poly_fits.pdf")

# ---- L3: train vs test error -------------------------------------------------------
degs = range(1, 16)
tr, te = [], []
for d in degs:
    m = make_pipeline(PolynomialFeatures(d), LinearRegression()).fit(X, y)
    tr.append(mean_squared_error(y, m.predict(X))); te.append(mean_squared_error(yt, m.predict(Xt)))
fig, ax = plt.subplots(figsize=(5, 3))
ax.plot(degs, tr, "o-", color=BLUE, label="training error")
ax.plot(degs, te, "o-", color=GOLD, label="test error")
ax.set_ylim(0, 0.4); ax.set_xlabel("model complexity (polynomial degree)"); ax.set_ylabel("mean squared error")
ax.axvspan(0.5, 2.5, color=RED, alpha=0.08); ax.axvspan(9.5, 15.5, color=RED, alpha=0.08)
ax.text(0.65, 0.36, "underfit", fontsize=8, color=RED); ax.text(13, 0.36, "overfit", fontsize=8, color=RED)
ax.legend(frameon=False, loc="upper center")
save(fig, "L3_train_test.pdf")

# ---- L3: bias-variance (conceptual) --------------------------------------------------
c = np.linspace(0.5, 10, 200)
bias2, var = 4 / c, 0.04 * c ** 1.6
fig, ax = plt.subplots(figsize=(5, 3))
ax.plot(c, bias2, color=BLUE, lw=2, label=r"bias$^2$")
ax.plot(c, var, color=GOLD, lw=2, label="variance")
ax.plot(c, bias2 + var + 0.3, color=GREEN, lw=2.5, label="expected test error")
ax.axhline(0.3, color=GREY, ls=":", lw=1); ax.text(8.2, 0.38, "noise", fontsize=8, color=GREY)
best = c[np.argmin(bias2 + var)]
ax.axvline(best, color="black", ls="--", lw=1); ax.text(best + 0.15, 0.08, "best complexity", fontsize=8)
ax.set_ylim(0, 4); ax.set_xticks([]); ax.set_yticks([])
ax.set_xlabel("model complexity $\\rightarrow$"); ax.set_ylabel("error")
ax.legend(frameon=False, loc="upper right")
save(fig, "L3_bias_variance.pdf")

# ---- L3: ridge and lasso coefficient paths (diabetes) ---------------------------------
d = load_diabetes(as_frame=True)
Xs = StandardScaler().fit_transform(d.data)
alphas = np.logspace(-2, 3, 60)
fig, axes = plt.subplots(1, 2, figsize=(9, 3))
for ax, Model, name, al in [(axes[0], Ridge, "Ridge", alphas * 10), (axes[1], Lasso, "Lasso", alphas / 10)]:
    coefs = np.array([Model(alpha=a, max_iter=10000).fit(Xs, d.target).coef_ for a in al])
    for j, col in enumerate(d.data.columns):
        ax.plot(al, coefs[:, j], lw=1.5, label=col if name == "Lasso" else None)
    ax.set_xscale("log"); ax.axhline(0, color=GREY, lw=0.8)
    ax.set_title(f"{name}: coefficients shrink as $\\lambda$ grows", fontsize=9)
    ax.set_xlabel(r"penalty $\lambda$ (alpha)")
axes[0].set_ylabel("coefficient")
axes[1].legend(frameon=False, fontsize=7, ncol=2, loc="upper right")
save(fig, "L3_paths.pdf")

# ---- L4: simple linear regression on tips ---------------------------------------------
m = LinearRegression().fit(tips[["total_bill"]], tips["tip"])
g = np.linspace(0, 52, 100)
fig, ax = plt.subplots(figsize=(4.8, 3.2))
ax.scatter(tips["total_bill"], tips["tip"], color=BLUE, alpha=0.55, s=16)
ax.plot(g, m.intercept_ + m.coef_[0] * g, color=GOLD, lw=2.5,
        label=f"tip = {m.intercept_:.2f} + {m.coef_[0]:.3f} $\\times$ bill")
ax.set_xlabel("total bill ($)"); ax.set_ylabel("tip ($)"); ax.legend(frameon=False, fontsize=8)
save(fig, "L4_simple_fit.pdf")

# ---- L4: residual plot -----------------------------------------------------------------
X2, y = tips[["total_bill", "size"]], tips["tip"]
Xtr, Xte, ytr, yte = train_test_split(X2, y, test_size=0.25, random_state=1)
lr = LinearRegression().fit(Xtr, ytr)
fig, ax = plt.subplots(figsize=(4.6, 3))
ax.scatter(lr.predict(Xtr), ytr - lr.predict(Xtr), color=BLUE, alpha=0.6, s=16)
ax.axhline(0, color=GOLD, lw=2)
ax.set_xlabel("fitted tip ($)"); ax.set_ylabel("residual ($)"); ax.set_title("Residuals vs fitted", fontsize=10)
save(fig, "L4_residuals.pdf")

# ---- L4: regression tree as a step function ----------------------------------------------
t2 = DecisionTreeRegressor(max_depth=2, random_state=0).fit(tips[["total_bill"]], tips["tip"])
fig, ax = plt.subplots(figsize=(4.8, 3.2))
ax.scatter(tips["total_bill"], tips["tip"], color=BLUE, alpha=0.5, s=16)
gg = np.linspace(0, 52, 600).reshape(-1, 1)
ax.plot(gg, t2.predict(pd.DataFrame(gg, columns=["total_bill"])), color=GOLD, lw=2.5, label="tree, depth 2")
ax.plot(g, m.intercept_ + m.coef_[0] * g, color=GREEN, lw=1.5, ls="--", label="linear regression")
ax.set_xlabel("total bill ($)"); ax.set_ylabel("tip ($)"); ax.legend(frameon=False, fontsize=8)
save(fig, "L4_tree_steps.pdf")

bc = load_breast_cancer(as_frame=True)
Xtr, Xte, ytr, yte = train_test_split(bc.data, bc.target, test_size=0.25, random_state=0, stratify=bc.target)

# ---- L4: depth vs accuracy -----------------------------------------------------------------
depths = range(1, 11)
tr = [DecisionTreeClassifier(max_depth=k, random_state=0).fit(Xtr, ytr).score(Xtr, ytr) for k in depths]
te = [DecisionTreeClassifier(max_depth=k, random_state=0).fit(Xtr, ytr).score(Xte, yte) for k in depths]
fig, ax = plt.subplots(figsize=(4.6, 3))
ax.plot(depths, tr, "o-", color=BLUE, label="training accuracy")
ax.plot(depths, te, "o-", color=GOLD, label="test accuracy")
ax.set_xlabel("max_depth"); ax.set_ylabel("accuracy"); ax.legend(frameon=False)
save(fig, "L4_depth.pdf")
print("Day 2 figures written to", HERE)
