
import random
import os

people = ["Michael", "Dylan", "Kevin", "Ethan"]

receivers = people.copy()
random.shuffle(receivers)

while any(people[i] == receivers[i] for i in range(len(people))):
    random.shuffle(receivers)

for i in range(len(people)):
    os.system("cls")
    input(f"{people[i]}, press Enter to see your match...")
    print(f"\nYou are buying a gift for {receivers[i]}")
    input("\nPress Enter to hide...")
    
os.system("cls")
print("Done!")
