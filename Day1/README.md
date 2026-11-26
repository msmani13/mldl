# MMTTP Teacher Training 2026 — Day 1 (1 December 2026)

## L1 — Introduction to Python programming for statistical analysis (90 min)

| File | What it is |
|---|---|
| `slides/L1-Python-for-Statistics.pdf` | Slides (Beamer, metropolis theme, 16:9, 49 pages) |
| `slides/L1-Python-for-Statistics.tex` | LaTeX source — compile with `latexmk -pdf L1-Python-for-Statistics.tex` |
| `slides/figures/make_figures.py` | Regenerates the three figures (`clt.pdf`, `hist.pdf`, `four.pdf`) |
| `lab/L1-Python-Lab.ipynb` [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day1/lab/L1-Python-Lab.ipynb) | Lab notebook for Google Colab: exercises with hidden solutions |
| `lab/tips.csv` | Data set used in the lab (offline fallback; the notebook loads it from the web) |

Timing plan: 0–10 why Python + Colab · 10–30 Python basics · 30–45 data structures ·
45–60 NumPy · 60–78 Pandas · 78–88 Matplotlib · 88–90 wrap-up.

Each orange "Try it in the lab notebook" box in the slides points to a section (0–5) of the notebook.
Solutions are hidden in Colab (form view): double-click a "Solution" cell to reveal it.

## L2 — Statistical inference (90 min) — *skeleton*

| File | What it is |
|---|---|
| `slides/L2-Statistical-Inference.tex` / `.pdf` | Slide skeleton: sections and frame titles |
| `lab/L2-Lab.ipynb` [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day1/lab/L2-Lab.ipynb) | Lab notebook skeleton |

Planned topics: sampling distributions · point estimation (bias, MLE) · confidence intervals ·
hypothesis tests with `scipy.stats` · bootstrap and permutation tests.
