# # 13 - K-Means Clustering
#
# **Goal:** Group unlabeled numeric rows and interpret cluster centers.
#
# **Before starting:** Modules 02–04: arrays, scaling, tables and scatterplots.
#
# Run one example at a time. Predict its output, then type the practice code yourself. The check notes describe the expected result, not the solution. If you get stuck, read the explanation and modify the example before moving on.

# ## 1. Clustering instead of predicting labels
#
# Clustering groups rows without a known target. K-Means starts with k centers, assigns points to their nearest center, then moves each center to the mean of the assigned points. Repeat until assignments stabilize. This one-dimensional example shows one update.

values = [1, 2, 9, 10]
group_a = [1, 2]
group_b = [9, 10]
print(sum(group_a) / len(group_a))
print(sum(group_b) / len(group_b))

# **Practice.** Assign the value 8 to the closer of those updated centers.
#
# **Check:** Group B.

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

# ## 2. Prepare numeric features
#
# There is no y here: we explore similarities in Level, Attack and Speed, without using the win label. Scale the numeric columns so that distance is less dominated by larger units.

from sklearn.preprocessing import StandardScaler

X = df[["Level", "Attack", "Speed"]]
scaler = StandardScaler()
stats = scaler.fit_transform(X)
print(stats[:3].round(2))

# **Practice.** Explain why adding Won would change the meaning of the groups.
#
# **Check:** Clusters would use the outcome rather than only pre-battle statistics.

# Write your own code here.

# ## 3. Fit and inspect clusters
#
# n_clusters sets k. n_init tries several sets of starting centers. fit_predict learns centers and returns the assigned group for each row. The numeric group labels are arbitrary names, not ranks.

from sklearn.cluster import KMeans

model = KMeans(n_clusters=3, n_init=10, random_state=42)
df["Group"] = model.fit_predict(stats)
print(df["Group"].value_counts())
print(df.groupby("Group")[["Level", "Attack", "Speed"]].mean().round(1))
print("Inertia:", model.inertia_)

# **Practice.** Fit four groups and give each a descriptive name based on the average features.
#
# **Check:** Four cluster labels; names are your interpretation, not ground truth.

# Write your own code here.

# ## 4. Visualize the result
#
# A scatterplot can show two of three clustering features. Points that overlap in this 2D plot may differ on the omitted feature. Color indicates the assigned cluster.

import matplotlib.pyplot as plt

plt.scatter(df["Attack"], df["Speed"], c=df["Group"], cmap="viridis")
plt.xlabel("Attack")
plt.ylabel("Speed")
plt.title("K-means cluster assignments")
plt.show()

# **Practice.** Plot Level against Speed instead.
#
# **Check:** Group labels remain the same because this changes only the view.

# Write your own code here.

# ## Independent checkpoint
#
# Complete K_Means.py. Compare k = 2, 3 and 4 using inertia and interpretability. Explain why lower inertia alone cannot identify the best k.
#
# Try without copying the worked examples. You are ready to move on when you can explain your code and recreate it without looking.

# Write your checkpoint solution here.

# Next: [ 14 - Principal Component Analysis](../14%20-%20Principal%20Component%20Analysis/Study_Guide.ipynb).
