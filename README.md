# MMTTP Teacher Training 2026 — Statistics, Python and Machine Learning

Malaviya Mission Teacher Training Programme · 1–3 December 2026
Resource person: **Rishikesh Yadav**, School of Mathematical and Statistical Sciences, IIT Mandi

Six 90-minute lectures, each with LaTeX (Beamer) slides and a Jupyter lab notebook that runs in
[Google Colab](https://colab.research.google.com).

| Day | Lecture | Topic | Status | Lab |
|---|---|---|---|---|
| [Day 1](Day1/) · 1 Dec | L1 | Introduction to Python programming for statistical analysis | ✅ slides + lab | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day1/lab/L1-Python-Lab.ipynb) |
| | L2 | Statistical inference: estimation and hypothesis testing | ✅ slides + lab | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day1/lab/L2-Lab.ipynb) |
| [Day 2](Day2/) · 2 Dec | L3 | Introduction to statistical learning | skeleton | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day2/lab/L3-Lab.ipynb) |
| | L4 | Introduction to linear regression and its applications | skeleton | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day2/lab/L4-Lab.ipynb) |
| [Day 3](Day3/) · 3 Dec | L5 | Introduction and overview of machine learning | skeleton | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day3/lab/L5-Lab.ipynb) |
| | L6 | Basic introduction to common machine learning algorithms | skeleton | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yadavrishikesh/MMTTP-teacher-training-2026/blob/main/Day3/lab/L6-Lab.ipynb) |

## Layout
```
DayN/
  slides/   LN-*.tex, LN-*.pdf, figures/
  lab/      LN-Lab.ipynb (+ data)
```

## Using the lab notebooks
Click an **Open in Colab** badge in the table above (or at the top of each notebook): the notebook opens directly
in Google Colab. Use *File → Save a copy in Drive* to keep your own edits. Exercises are marked ✏️; solutions are in hidden
cells (double-click to reveal).

## Building the slides
```bash
cd Day1/slides && latexmk -pdf L1-Python-for-Statistics.tex
```
