# 04 - Data Visualization
# Does a higher Attack always mean more damage?
# Guess first, then run this file. These are made-up tournament stats.

# Path finds the CSV from this script, even if you run it from another folder.
from pathlib import Path
# pandas reads the CSV into a table called a DataFrame. pd is its nickname.
import pandas as pd
# pyplot draws charts. Calling show opens the finished figure.
import matplotlib.pyplot as plt

data_file = Path(__file__).resolve().parents[1] / "Data" / "battles.csv"
df = pd.read_csv(data_file)

print(df.columns)
fig, axes = plt.subplots(1, 3, figsize=(12, 4))

# 1. A histogram counts battles in each range of damage.
axes[0].hist(df["Damage"], bins=8, edgecolor="white")
axes[0].set(title="Damage distribution", xlabel="Damage", ylabel="Battles")

# 2. A bar compares one summary number per captain.
rates = df.groupby("Crew")["Won"].mean()
axes[1].bar(rates.index, rates, color="teal")
axes[1].set(title="Crew records", xlabel="Captain", ylabel="Win rate", ylim=(0, 1))

# 3. Each dot is a battle. Look for different heights at the same Attack.
axes[2].scatter(df["Attack"], df["Damage"], alpha=0.6)
axes[2].set(title="Attack vs damage", xlabel="Attack", ylabel="Damage")
plt.tight_layout()
plt.show()

# Your turn! Color the dots with c=df['Level']. What explains some of that spread?
