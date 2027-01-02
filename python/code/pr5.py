"""Demonstrate the use of looping statements in Python.

Practical 5:
1. while loop
2. for loop
3. nested loop
"""

# While loop
count = 1
print("While Loop:")
while count <= 5:
    print(count, end=" ")
    count += 1
print()

# For loop
print("\nFor Loop:")
print("Using range(1, 6):", end=" ")
for i in range(1, 6):
    print(i, end=" ")
print()

fruits = ["Apple", "Banana", "Cherry", "Date"]
print("Fruits:", end=" ")
for fruit in fruits:
    print(fruit, end=" ")
print()

# Nested loop
print("\nNested Loop (Star Pattern):")
rows = 5
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end="")
    print()
