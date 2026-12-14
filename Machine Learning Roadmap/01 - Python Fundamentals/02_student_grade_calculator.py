


# Exercise 1 - Student Grade Calculator

# Create a list containing five grades
grades = [85,92,78,64,91]

# Create a function that calculates the average grade
def avg(grades):
    return sum(grades)/len(grades)

# Call the function and store the result
avg_grades = avg(grades)

# Print the average grade
print(avg_grades)

# Determine whether the student passed or failed
if avg_grades >= 70:
    print("Pass")
else:
    print("Fail")

# Loop through the list and print each grade
for grade in grades:
    print(grade)
    
    