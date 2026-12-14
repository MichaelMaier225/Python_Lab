# 13 - K-Means Clustering
# Can Professor Oak sort battles into three groups without seeing who won?
# Guess first, then run this file. These are made-up tournament stats.

# Path finds the CSV from this script, even if you run it from another folder.
from pathlib import Path
# pandas reads the CSV into a table called a DataFrame. pd is its nickname.
import pandas as pd
# pyplot draws charts. Calling show opens the finished figure.
import matplotlib.pyplot as plt
# StandardScaler puts stats on a comparable scale by centering and dividing by their spread.
from sklearn.preprocessing import StandardScaler
# KMeans groups similar rows around centers called centroids.
from sklearn.cluster import KMeans

data_file = Path(__file__).resolve().parents[1] / "Data" / "battles.csv"
df = pd.read_csv(data_file)

# 1. We are exploring all battles without giving the model any win labels.
X = df[["Level", "Attack", "Speed"]]
scaler = StandardScaler()
stats = scaler.fit_transform(X)

# 2. Assign each row to its closest center, then move centers to group averages.
# Repeat until stable. n_init tries ten starting arrangements.
model = KMeans(n_clusters=3, n_init=10, random_state=42)
df["Group"] = model.fit_predict(stats)
print(df[["Pokemon", "Group"]].head())
print(df.groupby("Group")[list(X.columns)].mean().round(1))

# 3. Group numbers are names, so group 2 is no better than group 0.
# Dots can overlap here because the model also used Level.
for number, group in df.groupby("Group"):
    plt.scatter(group["Attack"], group["Speed"], label=f"Group {number}")
plt.xlabel("Attack")
plt.ylabel("Speed")
plt.title("Professor Oak's battle groups")
plt.legend()
plt.show()

# Your turn! Try four groups. Name each one using its average stats.
