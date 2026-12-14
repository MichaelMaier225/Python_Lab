# 14 - Principal Component Analysis
# Can Nami draw a two-dimensional map of three stats?
# Guess first, then run this file. These are made-up tournament stats.

# Path finds the CSV from this script, even if you run it from another folder.
from pathlib import Path
# pandas reads the CSV into a table called a DataFrame. pd is its nickname.
import pandas as pd
# pyplot draws charts. Calling show opens the finished figure.
import matplotlib.pyplot as plt
# StandardScaler puts stats on a comparable scale by centering and dividing by their spread.
from sklearn.preprocessing import StandardScaler
# PCA finds new directions that capture as much variation as possible.
from sklearn.decomposition import PCA

data_file = Path(__file__).resolve().parents[1] / "Data" / "battles.csv"
df = pd.read_csv(data_file)

# 1. We are exploring all battles without giving the model any win labels.
X = df[["Level", "Attack", "Speed"]]
scaler = StandardScaler()
stats = scaler.fit_transform(X)

# 2. Imagine turning a 3D cloud of dots until its shadow spreads out the most.
# PC1 follows the widest spread. PC2 finds the widest direction perpendicular to it.
pca = PCA()
pca.fit(stats)
shares = pca.explained_variance_ratio_
print("Fraction of spread per component", shares.round(3))
print("Running total", shares.cumsum().round(3))

# 3. Keep two directions for a flat map. Each is a mix of the original stats.
keep = 2
points = pca.transform(stats)[:, :keep]
print("PC1 weights for Level, Attack, Speed", pca.components_[0].round(2))
print("Before and after", stats.shape, points.shape)
plt.scatter(points[:, 0], points[:, 1], alpha=0.7)
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.title(f"Nami's map keeps {shares[:keep].sum():.1%} of the variation")
plt.show()

# Your turn! Read the running total. How many directions would you need to keep 90%?
