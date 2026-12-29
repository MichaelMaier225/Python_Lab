# # 03 - Pandas
#
# **Goal:** Load, inspect, filter, clean, and summarize tabular data.
#
# **Before starting:** Modules 01–02: dictionaries, CSV, arrays and Boolean masks.
#
# Run one example at a time. Predict its output, then type the practice code yourself. The check notes describe the expected result, not the solution. If you get stuck, read the explanation and modify the example before moving on.

# ## 1. Series and DataFrames
#
# A Series is one labeled column. A DataFrame is a table made of columns. Create a tiny table from a dictionary whose values are lists of equal length.

import pandas as pd

stock = pd.DataFrame({"Product": ["Monitor", "Mouse", "Laptop"], "Units": [5, 3, 12]})
print(stock)
print(stock["Units"])

# **Practice.** Make a two-column table of three products with prices.
#
# **Check:** Three rows and two columns.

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

# ## 2. Inspect the table
#
# head() shows the first rows, shape gives (rows, columns), columns holds the names, and dtypes shows inferred data types. isna() detects missing values; sum() counts True values per column.

print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.isna().sum())

# **Practice.** Display the last three rows and count missing Snack values.
#
# **Check:** Use tail(3); compare the count with the example.

# Write your own code here.

# ## 3. Select and filter
#
# Single brackets select one Series, double brackets select multiple columns as a DataFrame. A comparison creates a Boolean mask. .loc[mask, columns] selects both rows and columns; .iloc selects by integer position.

print(df["Level"].head())
print(df[["Pokemon", "Level"]].head())
mask = df["Level"] >= 30
print(df.loc[mask, ["Pokemon", "Level"]].head())
print(df.iloc[0])

# **Practice.** Show Pokemon and Attack for winning battles (Won equals 1).
#
# **Check:** Every selected row must be a win; only two columns.

# Write your own code here.

# ## 4. Missing values and new columns
#
# fillna() substitutes a chosen value for missing entries; it does not change the original unless assigned back. Use copy() to work with a separate table. Do not assume missing means zero.

cleaned = df.copy()
cleaned["Snack"] = cleaned["Snack"].fillna("Unknown")
cleaned["AttackPerLevel"] = cleaned["Attack"] / cleaned["Level"]
print(cleaned[["Snack", "AttackPerLevel"]].head())

# **Practice.** Make a separate copy, fill missing Snack with "Not recorded", and confirm no Snack values are missing.
#
# **Check:** isna().sum() for Snack equals 0.

# Write your own code here.

# ## 5. Group and aggregate
#
# groupby() collects rows with matching keys. Applying size() counts battles; mean() on a 0/1 column gives the fraction of wins. Multiply by 100 to get percentages.

groups = df.groupby("Crew")["Won"]
print(groups.size())
rates = groups.mean() * 100
print(rates.round(1).sort_values(ascending=False))

# **Practice.** Find each Crew’s average Damage using groupby and mean. Sort highest first.
#
# **Check:** One numeric average per crew.

# Write your own code here.

# ## Independent checkpoint
#
# Complete Pandas.py using the battles CSV. Produce a table showing battle count, average Damage, and win rate by Crew for Level >= 30. Explain why a blank Snack should not be treated as 0.
#
# Try without copying the worked examples. You are ready to move on when you can explain your code and recreate it without looking.

# Write your checkpoint solution here.

# Next: [ 04 - Data Visualization](../04%20-%20Data%20Visualization/Study_Guide.ipynb).
