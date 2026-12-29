# # 01 - Python Fundamentals
#
# **Goal:** Write basic Python independently, then read and summarize a small local CSV.
#
# **Before starting:** No Python knowledge assumed. Use a Python 3 kernel.
#
# Run one example at a time. Predict its output, then type the practice code yourself. The check notes describe the expected result, not the solution. If you get stuck, read the explanation and modify the example before moving on.

# ## 1. Variables and print
#
# A variable is a name for a value. = assigns a value; print() displays the value. Text needs quotation marks, numbers do not.

name = "Pikachu"
level = 12
attack = 61
print(name)
print(level)
print(attack)

# **Practice.** Create variables named product, price, and quantity for a monitor priced at 120 with 3 in stock. Print them.
#
# **Check:** Monitor, 120, 3.

# Write your own code here.

# ## 2. Data types and arithmetic
#
# str is text, int is a whole number, float is a decimal, and bool is True or False. The +, -, *, / operators perform arithmetic; type() tells you the type of a value. int() converts numeric text to a whole number.

price = 120
quantity = 3
discount = 0.10
in_stock = True
print(type(price))
print(type(discount))
print(type(in_stock))
print(price * quantity)
print(price * (1 - discount))
print(int("12") + 3)

# **Practice.** Calculate the cost of 4 items priced at 25, with a 20% discount applied to the whole order. Print the result.
#
# **Check:** 80.0.

# Write your own code here.

# ## 3. Strings
#
# A string is a sequence of characters. A method is a function attached to an object; upper() returns uppercase text and len() returns the number of characters. These operations do not change the original string.

player = "Pikachu"
print(player.upper())
print(len(player))
print("Name: " + player)

# **Practice.** Store the string "monitor". Print its uppercase form and length.
#
# **Check:** MONITOR and 7.

# Write your own code here.

# ## 4. Conditions
#
# A comparison gives True or False. == checks equality; >= means at least; != means not equal. if runs its indented block when its condition is true; elif checks another condition, and else handles anything remaining. A colon starts the block.

score = 78
if score >= 90:
    print("A")
elif score >= 70:
    print("Pass")
else:
    print("Fail")

# **Practice.** Write an if/else that prints "Low stock" when quantity is 5 or less. Test with quantities 3 and 8.
#
# **Check:** Low stock for 3; In stock for 8.

# Write your own code here.

# ## 5. Lists and indexing
#
# A list stores several values in order. Index 0 is the first element. [1:3] selects indices 1 and 2 (the ending index is excluded). append() adds a value. len() and sum() return the count and total.

sales = [150, 230, 85, 310, 175]
print(sales[0])
print(sales[1:3])
sales.append(100)
print(len(sales))
print(sum(sales))

# **Practice.** Create a list of four grades: 90, 80, 70, 60. Print the third grade and the average using sum() / len().
#
# **Check:** 70 and 75.0.

# Write your own code here.

# ## 6. Loops
#
# for visits each item in a sequence, one at a time. The variable after for holds the current item. += adds to the existing value. range(3) produces 0, 1, 2.

sales = [150, 230, 85, 310, 175]
total = 0
for sale in sales:
    total += sale
    print(sale)
print(total)

# **Practice.** Count how many sales are at least 200 using a loop, an if statement and a counter that starts at 0.
#
# **Check:** 2.

# Write your own code here.

# ## 7. Dictionaries
#
# A dictionary stores key-value pairs. Instead of a numeric index, use a key such as "Monitor". items() yields each key and its value, which a loop can unpack into two variables.

inventory = {"Monitor": 5, "Keyboard": 23, "Mouse": 3}
print(inventory["Monitor"])
for product, units in inventory.items():
    print(product, units)

# **Practice.** Add "Laptop" with 12 units, then print the names of products with 5 units or fewer.
#
# **Check:** Monitor and Mouse.

# Write your own code here.

# ## 8. Functions
#
# def introduces a reusable operation. A parameter is an input name; return sends the answer back to the caller. The function does not run until you call it.

def average(values):
    total = sum(values)
    count = len(values)
    return total / count

grades = [85, 92, 78, 64, 91]
result = average(grades)
print(result)

# **Practice.** Write a function named revenue that takes price and units and returns their product. Call it with 75 and 4.
#
# **Check:** 300.

# Write your own code here.

# ## 9. Lists of dictionaries
#
# A CSV is a table. Each row can be represented as a dictionary, and the rows can be collected in a list. This is the structure you will use for the dataset. The two layers of [] mean pick a row, then pick a field.

battles = [
    {"Pokemon": "Pikachu", "Level": 12, "Won": 0},
    {"Pokemon": "Squirtle", "Level": 39, "Won": 1},
    {"Pokemon": "Bulbasaur", "Level": 49, "Won": 1}
]
print(battles[0]["Pokemon"])
for battle in battles:
    if battle["Won"] == 1:
        print(battle["Pokemon"])

# **Practice.** Calculate the number of wins by looping over the rows and adding the Won value.
#
# **Check:** 2.

# Write your own code here.

# ## 10. Imports and reading a CSV
#
# This is the first point where you need an import. import csv makes Python’s built-in CSV tools available. open() opens a file; with closes it safely when the indented block ends. DictReader reads each row as a dictionary using the header as keys. list() collects those rows; all CSV fields start as text. In a local notebook, ../ means move up to the parent folder. If you are using Colab, the separate setup below downloads the file into the current folder.

import csv
from pathlib import Path

data_file = Path(__file__).resolve().parents[1] / "Data" / "battles.csv"
if not data_file.exists():
    # Colab fallback: download the same dataset once.
    from urllib.request import urlretrieve
    data_file = Path("battles.csv")
    urlretrieve("https://raw.githubusercontent.com/MichaelMaier225/Python_Lab/main/Machine%20Learning%20Roadmap/Data/battles.csv", data_file)

with open(data_file, encoding="utf-8", newline="") as file:
    battles = list(csv.DictReader(file))

print(len(battles))
print(battles[0])
print(int(battles[0]["Level"]) + 1)

# **Practice.** Print the names of the first three rows using a loop over battles[:3].
#
# **Check:** Pikachu, Squirtle and Bulbasaur.

# Write your own code here.

# ## 11. Debugging
#
# Read the last line of an error first. TypeError often means the operation does not accept the types supplied; KeyError means a dictionary key is missing. This example fixes a common CSV mistake by converting a string to an integer before adding.

level_text = battles[0]["Level"]
print(type(level_text))
level = int(level_text)
print(level + 5)

# **Practice.** Explain why level_text + 5 would fail. Print the first row’s Damage as an integer.
#
# **Check:** A string and integer cannot be added directly; 56.

# Write your own code here.

# ## Independent checkpoint
#
# Without opening the examples, use the battle rows to count wins and compute the average Level (convert the CSV field to int). Then complete or redo 01_basic_syntax.py, 02_student_grade_calculator.py, 03_sales_revenue_calculator.py, and 04_inventory_management.py. Keep your own prior work; compare only after attempting.
#
# Try without copying the worked examples. You are ready to move on when you can explain your code and recreate it without looking.

# Write your checkpoint solution here.

# Next: [ 02 - NumPy](../02%20-%20NumPy/Study_Guide.ipynb).
