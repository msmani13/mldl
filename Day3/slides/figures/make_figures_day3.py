"""Figures for L5 (ML overview) and L6 (common ML algorithms).
Run from this folder: python make_figures_day3.py   (numpy, matplotlib, scikit-learn)
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.cluster import KMeans
from sklearn.datasets import load_iris, make_moons, load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

HERE = os.path.dirname(os.path.abspath(__file__))
BLUE, GOLD, GREEN, RED, GREY = "#306998", "#A6802D", "#2F6F5E", "#B03A2E", "#7C8296"
COLS = [BLUE, GOLD, GREEN]
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})


def save(fig, name):
    fig.savefig(os.path.join(HERE, name), bbox_inches="tight")
    plt.close(fig)


# ---- L5: supervised vs unsupervised view of iris ----------------------------------------
iris = load_iris()
pl, pw = iris.data[:, 2], iris.data[:, 3]
fig, axes = plt.subplots(1, 3, figsize=(10, 3), sharey=True)
for k, name in enumerate(iris.target_names):
    axes[0].scatter(pl[iris.target == k], pw[iris.target == k], color=COLS[k], s=16, label=name)
axes[0].set_title("Supervised: labels known", fontsize=10); axes[0].legend(frameon=False, fontsize=8)
axes[1].scatter(pl, pw, color=GREY, s=16); axes[1].set_title("Unsupervised: no labels", fontsize=10)
km = KMeans(n_clusters=3, n_init=10, random_state=0).fit(iris.data)
for k in range(3):
    axes[2].scatter(pl[km.labels_ == k], pw[km.labels_ == k], color=COLS[k], s=16, marker="s")
axes[2].set_title("k-means finds 3 groups", fontsize=10)
for ax in axes:
    ax.set_xlabel("petal length (cm)")
axes[0].set_ylabel("petal width (cm)")
save(fig, "L5_iris_views.pdf")

# ---- L6: decision boundaries of four algorithms ----------------------------------------
X, y = make_moons(300, noise=0.25, random_state=0)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=0)
xx, yy = np.meshgrid(np.linspace(-1.8, 2.8, 300), np.linspace(-1.3, 1.8, 300))
grid = np.c_[xx.ravel(), yy.ravel()]


def boundary(ax, model, title):
    model.fit(Xtr, ytr)
    z = model.predict(grid).reshape(xx.shape)
    ax.contourf(xx, yy, z, alpha=0.18, colors=[BLUE, GOLD], levels=[-0.5, 0.5, 1.5])
    ax.scatter(Xtr[:, 0], Xtr[:, 1], c=[COLS[i] for i in ytr], s=10)
    ax.set_title(f"{title}\ntest accuracy {model.score(Xte, yte):.2f}", fontsize=9)
    ax.set_xticks([]); ax.set_yticks([])


fig, axes = plt.subplots(1, 4, figsize=(11, 2.9))
for ax, (m, t) in zip(axes, [(LogisticRegression(), "Logistic regression"),
                             (DecisionTreeClassifier(max_depth=4, random_state=0), "Decision tree (depth 4)"),
                             (KNeighborsClassifier(15), "KNN (k = 15)"),
                             (SVC(), "SVM (RBF kernel)")]):
    boundary(ax, m, t)
save(fig, "L6_boundaries.pdf")

# ---- L6: KNN, effect of k -----------------------------------------------------------------
fig, axes = plt.subplots(1, 3, figsize=(9, 2.9))
for ax, k, lab in zip(axes, [1, 15, 150], ["overfit", "good", "underfit"]):
    m = KNeighborsClassifier(k)
    boundary(ax, m, f"k = {k} ({lab})")
    ax.set_title(f"k = {k} ({lab})\ntrain {m.score(Xtr, ytr):.2f}, test {m.score(Xte, yte):.2f}", fontsize=9)
save(fig, "L6_knn_k.pdf")

# ---- L6: SVM margin illustration ------------------------------------------------------------
rng = np.random.default_rng(3)
A = rng.normal([1, 1], 0.45, (25, 2)); B = rng.normal([3, 3], 0.45, (25, 2))
Xs = np.vstack([A, B]); ys = np.r_[np.zeros(25), np.ones(25)]
svm = SVC(kernel="linear", C=10).fit(Xs, ys)
w, b = svm.coef_[0], svm.intercept_[0]
g = np.linspace(-0.5, 4.5, 50)
fig, ax = plt.subplots(figsize=(3.8, 3.2))
ax.scatter(A[:, 0], A[:, 1], color=BLUE, s=18); ax.scatter(B[:, 0], B[:, 1], color=GOLD, s=18)
for off, st in [(0, "-"), (1, "--"), (-1, "--")]:
    ax.plot(g, (off - b - w[0] * g) / w[1], color="black", ls=st, lw=1.5 if off == 0 else 1)
sv = svm.support_vectors_
ax.scatter(sv[:, 0], sv[:, 1], s=110, facecolors="none", edgecolors=RED, lw=1.5, label="support vectors")
ax.set_xlim(-0.5, 4.5); ax.set_ylim(-0.5, 4.5); ax.set_xticks([]); ax.set_yticks([])
ax.legend(frameon=False, fontsize=8, loc="upper left")
save(fig, "L6_svm_margin.pdf")

# ---- L6: tree depth, train vs test (breast cancer) -----------------------------------------
bc = load_breast_cancer()
Xtr2, Xte2, ytr2, yte2 = train_test_split(bc.data, bc.target, test_size=0.25, random_state=0, stratify=bc.target)
ks = [1, 3, 5, 9, 15, 25, 50, 100, 150]
tr = [make_pipeline(StandardScaler(), KNeighborsClassifier(k)).fit(Xtr2, ytr2).score(Xtr2, ytr2) for k in ks]
te = [make_pipeline(StandardScaler(), KNeighborsClassifier(k)).fit(Xtr2, ytr2).score(Xte2, yte2) for k in ks]
fig, ax = plt.subplots(figsize=(4.6, 3))
ax.plot(ks, tr, "o-", color=BLUE, label="training accuracy")
ax.plot(ks, te, "o-", color=GOLD, label="test accuracy")
ax.set_xscale("log"); ax.set_xlabel("k (number of neighbours, log scale)"); ax.set_ylabel("accuracy")
ax.text(1.0, 0.935, "complex model\n(overfit risk)", fontsize=8, color=RED); ax.text(40, 0.975, "simple model\n(underfit)", fontsize=8, color=RED)
ax.legend(frameon=False, loc="lower left")
save(fig, "L6_knn_curve.pdf")
print("Day 3 figures written to", HERE)
