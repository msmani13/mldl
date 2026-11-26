# MMTTP Teacher Training 2026 — Day 1 (1 December 2026)

## L1 — Introduction to Python programming for statistical analysis (90 min)

| File | What it is |
|---|---|
| `slides/L1-Python-for-Statistics.pdf` | Slides (Beamer, 16:9) |
| `slides/L1-Python-for-Statistics.tex` | LaTeX source — compile with `latexmk -pdf L1-Python-for-Statistics.tex` |
| `slides/figures/make_figures.py` | Regenerates the three figures (`clt.pdf`, `hist.pdf`, `four.pdf`) |
| `lab/L1-Python-Lab.ipynb` [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day1/lab/L1-Python-Lab.ipynb) | Lab notebook for Google Colab: exercises with hidden solutions |
| `lab/tips.csv` | Data set used in the lab (offline fallback; the notebook loads it from the web) |

Timing plan: 0–10 why Python + Colab · 10–30 Python basics · 30–45 data structures · *break* ·
45–60 NumPy · 60–78 Pandas · 78–88 Matplotlib · 88–90 wrap-up.

Each orange "Try it in the lab notebook" box in the slides points to a section (0–5) of the notebook.
Solutions are hidden in Colab (form view): double-click a "Solution" cell to reveal it.

## L2 — Statistical inference: estimation and hypothesis testing (90 min)

| File | What it is |
|---|---|
| `slides/L2-Statistical-Inference.pdf` | Slides (Beamer, 16:9) |
| `slides/L2-Statistical-Inference.tex` | LaTeX source — `latexmk -pdf L2-Statistical-Inference.tex` |
| `slides/figures/make_figures_L2.py` | Regenerates the L2 figures (needs numpy, scipy, matplotlib) |
| `lab/L2-Lab.ipynb` [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day1/lab/L2-Lab.ipynb) | Lab notebook: short exercises with hidden solutions |

Timing plan: 0–5 what is inference · 5–20 population, sample, sampling · 20–33 point estimation ·
33–48 confidence intervals · *break* · 48–60 hypothesis testing ($H_0$/$H_1$, α, p-value, errors) ·
60–72 parametric tests · 72–82 non-parametric tests · 82–90 interpreting results.
