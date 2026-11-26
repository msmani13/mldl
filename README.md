# MMTTP Teacher Training 2026 — Statistics, Python and Machine Learning

Malaviya Mission Teacher Training Programme · 1–3 December 2026
Resource person: **Rishikesh Yadav**, School of Mathematical and Statistical Sciences, IIT Mandi

Six 90-minute lectures for teachers of undergraduate students. Each lecture has concise LaTeX (Beamer) slides
and a Google Colab lab notebook with short exercises and hidden solutions.

| Day | Lecture | Topics | Slides | Lab |
|---|---|---|---|---|
| [Day 1](Day1/) · 1 Dec | **L1** Introduction to Python programming for statistical analysis | basic Python operations and data structures; NumPy, Pandas, Matplotlib | [PDF](Day1/slides/L1-Python-for-Statistics.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day1/lab/L1-Python-Lab.ipynb) |
| | **L2** Statistical inference | population and sample; sampling; point and interval estimation; hypothesis testing ($H_0$/$H_1$, significance level, p-value); parametric and non-parametric tests; interpreting results | [PDF](Day1/slides/L2-Statistical-Inference.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day1/lab/L2-Lab.ipynb) |
| [Day 2](Day2/) · 2 Dec | **L3** Introduction to statistical learning | supervised learning; bias–variance trade-off; overfitting and underfitting; model selection and evaluation; Ridge and Lasso | [PDF](Day2/slides/L3-Statistical-Learning.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day2/lab/L3-Lab.ipynb) |
| | **L4** Linear regression and decision trees | linear regression and applications; fitting and prediction; decision trees for regression and classification; evaluation and interpretation; Python implementation | [PDF](Day2/slides/L4-Linear-Regression-and-Trees.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day2/lab/L4-Lab.ipynb) |
| [Day 3](Day3/) · 3 Dec | **L5** Introduction and overview of machine learning | concepts and applications; supervised, unsupervised and reinforcement learning; training and test data; features and target | [PDF](Day3/slides/L5-Machine-Learning-Overview.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day3/lab/L5-Lab.ipynb) |
| | **L6** Common ML algorithms | linear regression, decision trees, KNN, SVM; training and prediction; overfitting and underfitting; evaluation and cross-validation | [PDF](Day3/slides/L6-Common-ML-Algorithms.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day3/lab/L6-Lab.ipynb) |

## How each lecture is paced
Every deck follows the same rhythm so participants always know where they are:
- **Plan** slide with timings, and **learning outcomes**;
- a **“Where are we?”** roadmap at the start of each section;
- **Quick check** questions (answer appears on the next click) and **Key takeaways** closing each part;
- a **5-minute break** slide around the middle;
- orange **“Try it in the lab notebook”** boxes pointing to the matching Colab section.

## Layout
```
common/mmttp-preamble.tex   shared Beamer style (theme, colours, roadmap, quick checks, break slide)
DayN/slides/                LN-*.tex, LN-*.pdf, figures/ (+ make_figures_*.py)
DayN/lab/                   LN-Lab.ipynb (+ data)
```

## Using the lab notebooks
Click an **Open in Colab** badge: the notebook opens directly in Google Colab, with nothing to install.
Use *File → Save a copy in Drive* to keep your own edits. Data sets are built into scikit-learn or loaded from the web.

## Building the slides
```bash
cd Day2/slides && latexmk -pdf L3-Statistical-Learning.tex
```
