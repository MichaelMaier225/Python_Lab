# 01 - Python Fundamentals
# Who earned a spot on Luffy's crew?
# Guess first, then run this file. These are made-up tournament stats.

# Path finds the CSV from this script, even if you run it from another folder.
from pathlib import Path
# csv turns each line into a dictionary so we can look up stats by name.
import csv

data_file = Path(__file__).resolve().parents[1] / "Data" / "battles.csv"
with data_file.open() as file:
    battles = list(csv.DictReader(file))

# 1. What did we load? A list holds all battles. Index 0 gets the first one.
first = battles[0]
name = first["Pokemon"]  # str means text
level = int(first["Level"])  # CSV fields start as text
bonus = 1.5  # float means a number with a decimal point
print(f"{name.upper()} is level {level}. Bonus score = {level * bonus}")


# 2. Can we reuse the same rule for every battle?
def qualifies(battle):
    won = battle["Won"] == "1"  # A comparison gives True or False
    return won and int(battle["Level"]) >= 30


# 3. Which of the first ten battles qualify? The slice stops before index 10.
for battle in battles[:10]:
    if qualifies(battle):
        print(f"{battle['Pokemon']} gets an invite!")
    else:
        print(f"{battle['Pokemon']} needs another training arc.")

# Your turn! Raise 30 to 40. Can the number of invites go up? Explain why.
