# 03 - Pandas
# Which captain has the best win rate?
# Guess first, then run this file. These are made-up tournament stats.

# Path finds the CSV from this script, even if you run it from another folder.
from pathlib import Path
# pandas reads the CSV into a table called a DataFrame. pd is its nickname.
import pandas as pd

data_file = Path(__file__).resolve().parents[1] / "Data" / "battles.csv"
df = pd.read_csv(data_file)

# 1. Each row is one battle. The same Pokemon can battle again.
print(df.head())
print("Rows and columns", df.shape)
print("Blanks per column", df.isna().sum())

# 2. A blank snack means nobody recorded it. Keep that uncertainty.
df["Snack"] = df["Snack"].fillna("Unknown")
print(df.loc[df["Crew"] == "Nami", ["Pokemon", "Snack", "Won"]].head())

# 3. Won is 1 for a win and 0 for a loss. (1 + 0 + 1) / 3 is 67% rounded.
crews = df.groupby("Crew")["Won"]
print("Battle counts", crews.size())
print("Win percentages", (crews.mean() * 100).round(1).sort_values(ascending=False))

# Your turn! Filter to Level >= 30 before grouping. Does the ranking change?
