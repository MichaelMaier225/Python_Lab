# 02 - NumPy
# Can Pikachu give six teammates a Speed boost in one line?
# Guess first, then run this file. These are made-up tournament stats.

# Path finds the CSV from this script, even if you run it from another folder.
from pathlib import Path
# NumPy lets us do math on a whole array of numbers at once.
import numpy as np

data_file = Path(__file__).resolve().parents[1] / "Data" / "battles.csv"
# 1. Speed is column 4 when we count from zero. Skip the header row.
speed = np.loadtxt(data_file, delimiter=",", skiprows=1, usecols=4, dtype=int)
team = speed[:6]
print("First six speeds", team, team.shape)

# 2. Two squads of three. Reshaping keeps the same six values in order.
squads = team.reshape(2, 3)
print(squads)
print("First member of squad two", squads[1, 0])

# 3. Adding a single number to an array updates every value in the result.
boosted = squads + 10
print("Boosted speeds", boosted)
print("Average per squad", boosted.mean(axis=1))  # across each row
print("Fastest overall", boosted.max())

# Your turn! Try axis=0. Why do you get three averages instead of two?
