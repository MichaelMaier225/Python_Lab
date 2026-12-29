# # 02 - NumPy
#
# **Goal:** Manipulate arrays, select values, reshape, and summarize along either axis.
#
# **Before starting:** Module 01: lists, indexing, arithmetic, loops, and imports.
#
# Run one example at a time. Predict its output, then type the practice code yourself. The check notes describe the expected result, not the solution. If you get stuck, read the explanation and modify the example before moving on.

# ## 1. From lists to arrays
#
# NumPy is a library for numeric arrays. import numpy as np gives it a short alias. np.array() converts a list; unlike a list, multiplying an array by 2 multiplies each number.

import numpy as np

numbers = np.array([10, 20, 30, 40, 50])
print(numbers)
print(numbers * 2)
print(numbers.shape)
print(numbers.dtype)

# **Practice.** Create an array of [3, 5, 7]. Add 10 to all values.
#
# **Check:** [13 15 17].

# Write your own code here.

# ## 2. Two dimensions
#
# A 2D array has rows and columns. shape is a tuple of dimension lengths; ndim is the number of dimensions; size counts elements. [row, column] uses zero-based positions. A colon selects all entries along an axis.

grid = np.array([[10, 20, 30], [40, 50, 60]])
print(grid.shape)
print(grid.ndim)
print(grid.size)
print(grid[1, 1])
print(grid[:, 0])

# **Practice.** Print the second row and last column.
#
# **Check:** [40 50 60] and [30 60].

# Write your own code here.

# ## 3. Reshape and vectorized operations
#
# reshape changes the layout without changing the number of elements. NumPy can apply arithmetic across every element without an explicit loop (vectorization).

reshaped = grid.reshape(3, 2)
print(reshaped)
print(reshaped + 10)

# **Practice.** Reshape grid into one row with six columns, then multiply by 3.
#
# **Check:** Shape (1, 6); first element 30.

# Write your own code here.

# ## 4. Summaries and axes
#
# sum(), mean(), min(), max(), and std() summarize arrays. std() measures spread using population standard deviation by default. axis=0 summarizes down the rows (one value per column); axis=1 summarizes across columns (one per row).

print(grid.sum())
print(grid.mean())
print(grid.min(), grid.max())
print(grid.std())
print(grid.mean(axis=0))
print(grid.mean(axis=1))

# **Practice.** Calculate row sums and column sums.
#
# **Check:** [60 150] and [50 70 90].

# Write your own code here.

# ## 5. Boolean masks
#
# An array comparison returns True or False for each element. Use that mask inside [] to select only the values that match. This is like a loop with an if condition but without writing the loop.

mask = numbers >= 30
print(mask)
print(numbers[mask])

# **Practice.** Select only numbers strictly smaller than 40 and calculate their average.
#
# **Check:** [10 20 30], average 20.

# Write your own code here.

# ## Independent checkpoint
#
# Complete NumPy.py independently. Then create a 3 x 2 array and calculate the average of every column, select all values above 25, and explain when a NumPy array is preferable to a Python list.
#
# Try without copying the worked examples. You are ready to move on when you can explain your code and recreate it without looking.

# Write your checkpoint solution here.

# Next: [ 03 - Pandas](../03%20-%20Pandas/Study_Guide.ipynb).
