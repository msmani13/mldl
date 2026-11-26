# MMTTP Teacher Training 2026 — Statistics, Python and Machine Learning

Malaviya Mission Teacher Training Programme · 1–3 December 2026
Resource person: **Rishikesh Yadav**, School of Mathematical and Statistical Sciences, IIT Mandi

Six 90-minute lectures, each with LaTeX (Beamer) slides and a Jupyter lab notebook that runs in
[Google Colab](https://colab.research.google.com).

| Day | Lecture | Topic | Status |
|---|---|---|---|
| [Day 1](Day1/) · 1 Dec | L1 | Introduction to Python programming for statistical analysis | ✅ slides + lab |
| | L2 | Statistical inference | skeleton |
| [Day 2](Day2/) · 2 Dec | L3 | Introduction to statistical learning | skeleton |
| | L4 | Introduction to linear regression and its applications | skeleton |
| [Day 3](Day3/) · 3 Dec | L5 | Introduction and overview of machine learning | skeleton |
| | L6 | Basic introduction to common machine learning algorithms | skeleton |

## Layout
```
DayN/
  slides/   LN-*.tex, LN-*.pdf, figures/
  lab/      LN-Lab.ipynb (+ data)
```

## Using the lab notebooks
Open <https://colab.research.google.com> → *File → Open notebook → GitHub*, paste this repository's URL,
and pick a notebook — or upload the `.ipynb` file directly. Exercises are marked ✏️; solutions are in hidden
cells (double-click to reveal).

## Building the slides
```bash
cd Day1/slides && latexmk -pdf L1-Python-for-Statistics.tex
```
