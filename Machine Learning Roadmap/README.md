# Machine Learning Roadmap

A practical, cumulative Python and machine learning course. Start at module 01 even if you have taken ML classes before. The aim is to write code independently, not just run a finished example.

## Start locally (Windows CMD)

Open CMD in the roadmap folder. Jupyter must be installed in your Python environment.

```cmd
py -m pip install notebook
jupyter notebook
```

If Windows cannot find the jupyter command, use:

```cmd
py -m notebook
```

Open the first module and then Study_Guide.ipynb. Python fundamentals uses only the standard library. Before module 02, install the remaining libraries into the same Python environment/kernel:

```cmd
py -m pip install numpy pandas matplotlib scikit-learn
```

You may also run the matching Study_Guide.py files with Python. They contain the same worked examples and practice prompts as the notebooks. The existing practice scripts remain separate; do not overwrite your own completed work.

## How to study

- Run one short example at a time. Say what it does, then write the practice exercise in its own cell.
- The check notes give a target or interpretation, not the full answer. If stuck, revisit the example and change one thing at a time.
- Complete the independent checkpoint and original practice script before advancing. Restart the kernel and run the worked examples from top to bottom if notebook state becomes confusing.
- Keep the folder structure intact. Modules use the existing Data/battles.csv locally, with a GitHub fallback for Colab. The dataset has 96 fictional rows and invented stats, not real outcomes. Damage is numeric; Won is 0/1. Level, Attack and Speed are pre-battle features.
- Modules 05–12 and 15 use a reproducible held-out practice/validation split. Repeated comparisons are not final test scores. On a real project, keep an untouched test set and consider grouped splits when entities repeat.
- Months 1–2: fundamentals, NumPy, pandas and visualization. Months 3–5: supervised learning. Months 6–7: clustering, PCA, neural networks and independent projects. Advance by skill, not just a calendar.

## Modules

- [01 - Python Fundamentals](01%20-%20Python%20Fundamentals/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/01%20-%20Python%20Fundamentals/Study_Guide.ipynb)
- [02 - NumPy](02%20-%20NumPy/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/02%20-%20NumPy/Study_Guide.ipynb)
- [03 - Pandas](03%20-%20Pandas/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/03%20-%20Pandas/Study_Guide.ipynb)
- [04 - Data Visualization](04%20-%20Data%20Visualization/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/04%20-%20Data%20Visualization/Study_Guide.ipynb)
- [05 - Linear Regression](05%20-%20Linear%20Regression/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/05%20-%20Linear%20Regression/Study_Guide.ipynb)
- [06 - Logistic Regression](06%20-%20Logistic%20Regression/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/06%20-%20Logistic%20Regression/Study_Guide.ipynb)
- [07 - K-Nearest Neighbors](07%20-%20K-Nearest%20Neighbors/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/07%20-%20K-Nearest%20Neighbors/Study_Guide.ipynb)
- [08 - Naive Bayes](08%20-%20Naive%20Bayes/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/08%20-%20Naive%20Bayes/Study_Guide.ipynb)
- [09 - Support Vector Machines](09%20-%20Support%20Vector%20Machines/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/09%20-%20Support%20Vector%20Machines/Study_Guide.ipynb)
- [10 - Decision Trees](10%20-%20Decision%20Trees/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/10%20-%20Decision%20Trees/Study_Guide.ipynb)
- [11 - Random Forests](11%20-%20Random%20Forests/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/11%20-%20Random%20Forests/Study_Guide.ipynb)
- [12 - Gradient Boosting](12%20-%20Gradient%20Boosting/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/12%20-%20Gradient%20Boosting/Study_Guide.ipynb)
- [13 - K-Means Clustering](13%20-%20K-Means%20Clustering/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/13%20-%20K-Means%20Clustering/Study_Guide.ipynb)
- [14 - Principal Component Analysis](14%20-%20Principal%20Component%20Analysis/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/14%20-%20Principal%20Component%20Analysis/Study_Guide.ipynb)
- [15 - Neural Networks](15%20-%20Neural%20Networks/Study_Guide.ipynb) · [Colab](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/15%20-%20Neural%20Networks/Study_Guide.ipynb)

Colab links open the main branch. Use File > Save a copy in Drive to retain your edits.
