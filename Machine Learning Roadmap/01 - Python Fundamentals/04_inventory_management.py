# Exercise 3 - Inventory Management

# Create a dictionary containing the following products and quantities:
# Laptop: 12
# Monitor: 5
# Keyboard: 23
# Mouse: 3
# Headphones: 8

inventory = {"Laptop":12,"Monitor":5,"Keyboard":23,"Mouse":3,"Headphones":8}

# Create a function that calculates the total inventory

def total(inventory):
    return sum(inventory.values())

# Call the function and store the result

total_inventory = total(inventory)

# Print the total inventory
print(total_inventory)

# Create a function that calculates the average inventory per product
def avg(inventory):
    return total(inventory)/len(inventory)


# Call the function and store the result
avg_inventory = avg(inventory)


# Print the average inventory
print(avg_inventory)

# Loop through the dictionary and print each product and its quantity
for y,z in inventory.items():
    print(y,z)


# Inside the loop, determine the stock status:
# If the quantity is 5 or less, print "Low Stock"
# Otherwise, print "In Stock"

    if z <= 5:
        print("Low Stock")
    else:
        print("In stock")