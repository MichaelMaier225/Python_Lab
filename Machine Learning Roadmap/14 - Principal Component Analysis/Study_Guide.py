# # 14 - Principal Component Analysis
#
# **Goal:** Compress numeric features and explain retained variance.
#
# **Before starting:** Modules 02, 04 and 13: arrays, scatterplots, scaling and clustering.
#
# Run one example at a time. Predict its output, then type the practice code yourself. The check notes describe the expected result, not the solution. If you get stuck, read the explanation and modify the example before moving on.

# ## 1. Reduce dimensions
#
# PCA transforms correlated numeric features into new axes called principal components. The first component captures the greatest variance; each later component captures the most remaining variance along an orthogonal axis. Imagine two features that increase together: their sum can capture much of their shared pattern.

import numpy as np

first = np.array([1, 2, 3])
second = np.array([2, 4, 6])
print(first + second)

# **Practice.** Explain why knowing first determines second in this toy example.
#
# **Check:** second is exactly twice first; the two columns are redundant.

# Write your own code here.

# ## Load the local dataset
#
# You saw CSV files in module 01. Here we use pandas to read them into a DataFrame (a table). The usual notebook location is inside the module folder. The first line records the relative path; the next line reads the table. In Colab, where the repository is not on disk, the same unchanged CSV is loaded from GitHub instead. You do not need to memorize the path-checking setup.

from pathlib import Path
import pandas as pd

data_file = Path(__file__).resolve().parents[1] / "Data" / "battles.csv"
if not data_file.exists():
    data_file = "https://raw.githubusercontent.com/MichaelMaier225/Python_Lab/main/Machine%20Learning%20Roadmap/Data/battles.csv"

df = pd.read_csv(data_file)
print(df.head(3))

# ## 2. Standardize inputs
#
# PCA looks at variance. Standardizing makes columns comparable when their units and spreads differ. Here we explore the full data without a prediction target. In a prediction pipeline, fit both the scaler and PCA only on training data.

from sklearn.preprocessing import StandardScaler

X = df[["Level", "Attack", "Speed"]]
stats = StandardScaler().fit_transform(X)
print(stats.shape)

# ## 3. Fit and interpret variance
#
# explained_variance_ratio_ gives the fraction of total variance captured by each component. cumsum() accumulates these fractions. components_ contains the component directions; these are combinations of the original standardized features.

from sklearn.decomposition import PCA

pca = PCA()
pca.fit(stats)
print(pca.explained_variance_ratio_.round(3))
print(pca.explained_variance_ratio_.cumsum().round(3))
print(pca.components_[0].round(2))

# **Practice.** Use the cumulative values to determine how many components retain at least 90% of variance.
#
# **Check:** Choose the smallest position whose cumulative value is at least 0.90.

# Write your own code here.

# ## 4. Transform and plot
#
# transform projects each row onto learned axes. n_components=2 keeps the first two. The output has the same row count but fewer columns; the axes are not the original features.

import matplotlib.pyplot as plt

pca2 = PCA(n_components=2)
points = pca2.fit_transform(stats)
print(points.shape)
plt.scatter(points[:, 0], points[:, 1], alpha=0.6)
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.title("PCA projection")
plt.show()

# **Practice.** Fit a one-component PCA and compare its shape and explained variance with two components.
#
# **Check:** One column instead of two; variance retained cannot increase.

# Write your own code here.

# ## Independent checkpoint
#
# Complete PCA.py. Report retained variance for one, two, and three components. Explain why a component is not necessarily a single original feature.
#
# Try without copying the worked examples. You are ready to move on when you can explain your code and recreate it without looking.

# Write your checkpoint solution here.

# Next: [ 15 - Neural Networks](../15%20-%20Neural%20Networks/Study_Guide.ipynb).
