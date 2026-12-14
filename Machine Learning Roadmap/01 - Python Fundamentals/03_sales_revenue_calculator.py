# Exercise 2 - Sales Revenue Calculator

# Create a list of daily sales: 150, 230, 85, 310, 175
sales = [150,230,85,310,175]

# Create a function that calculates total sales
def total(sales):
    return sum(sales)

# Call the function and store the result
total_sales = total(sales)

# Print the total sales
print(total_sales)

# Create a function that calculates average daily sales
def avg(sales):
    return total(sales)/len(sales)

# Call the function and store the result
avg_sales = avg(sales)

# Print the average daily sales
print(avg_sales)

# Loop through each daily sale and print its value
for sale in sales:
    print(sale)

# Determine whether each daily sale met the $200 target
# Print "Target Met" or "Target Missed" for each sale

    if sale >= 200:
        print("Target Met")
    else:
        print("Target Missed")