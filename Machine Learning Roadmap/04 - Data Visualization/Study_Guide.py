# # 04 - Data Visualization
#
# **Goal:** Choose and create appropriate charts with clear titles and units.
#
# **Before starting:** Module 03: select columns, filter rows and group values.
#
# Run one example at a time. Predict its output, then type the practice code yourself. The check notes describe the expected result, not the solution. If you get stuck, read the explanation and modify the example before moving on.

# ## 1. A simple chart
#
# Matplotlib draws plots. plt.plot(x, y) connects points in the given order. xlabel, ylabel and title label the axes and figure. show() displays it.

import matplotlib.pyplot as plt

days = [1, 2, 3, 4]
sales = [150, 230, 85, 310]
plt.plot(days, sales, marker="o")
plt.xlabel("Day")
plt.ylabel("Sales ($)")
plt.title("Daily sales")
plt.show()

# **Practice.** Create a line plot with five days of your own numeric data and label both axes.
#
# **Check:** Five points in time order.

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

# ## 2. Histogram: distribution
#
# A histogram groups numeric values into intervals (bins) and counts how many fall into each interval. It answers a different question than a bar chart of categories.

plt.hist(df["Damage"], bins=8, edgecolor="black")
plt.xlabel("Damage")
plt.ylabel("Battle count")
plt.title("Damage distribution")
plt.show()

# **Practice.** Make a histogram of Level with 6 bins.
#
# **Check:** Horizontal axis is Level; vertical axis counts rows.

# Write your own code here.

# ## 3. Bar chart: compare groups
#
# First use pandas to calculate one value per group. The Series index contains the crew names; its values contain win rates. bar() plots one height per category.

rates = df.groupby("Crew")["Won"].mean()
plt.bar(rates.index, rates)
plt.ylim(0, 1)
plt.xlabel("Crew")
plt.ylabel("Win fraction")
plt.title("Win rates by crew")
plt.show()

# **Practice.** Plot average damage by crew instead of win rate.
#
# **Check:** One bar per crew; ylabel is Damage, not Win fraction.

# Write your own code here.

# ## 4. Scatterplot: relationships
#
# Each dot represents one row. scatter(x, y) requires paired values of the same length. alpha makes overlapping dots easier to see. Correlation is not proof that one variable causes the other.

plt.scatter(df["Attack"], df["Damage"], alpha=0.6)
plt.xlabel("Attack")
plt.ylabel("Damage")
plt.title("Attack vs damage")
plt.show()

# **Practice.** Plot Level against Damage. Describe the pattern and whether a scatterplot alone proves causation.
#
# **Check:** Both axes are numeric; every point is one battle.

# Write your own code here.

# ## Independent checkpoint
#
# Complete Data_Visualization.py. Use one histogram, one bar chart and one scatterplot. Explain in a sentence what each chart tells you and why you chose it.
#
# Try without copying the worked examples. You are ready to move on when you can explain your code and recreate it without looking.

# Write your checkpoint solution here.

# Next: [ 05 - Linear Regression](../05%20-%20Linear%20Regression/Study_Guide.ipynb).
