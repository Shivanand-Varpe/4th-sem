"""Perform operations on a List in Python.

Practical 7:
1. Create a List
2. Access List
3. Update List
4. Delete List
"""

# 1. Create a List
print("1. Create a List")
fruits = ["Apple", "Banana", "Cherry", "Date", "Elderberry"]
print("Created list:", fruits)

# 2. Access List
print("\n2. Access List")
print("First element:", fruits[0])
print("Third element:", fruits[2])
print("Last element:", fruits[-1])
print("Elements from index 1 to 3:", fruits[1:4])

# 3. Update List
print("\n3. Update List")
print("Before update:", fruits)
fruits[1] = "Blueberry"
fruits[3:5] = ["Grape", "Kiwi"]
print("After update:", fruits)

# 4. Delete List
print("\n4. Delete List")
print("Before deletion:", fruits)
del fruits[0]
print("After deleting index 0:", fruits)
fruits.remove("Kiwi")
print("After removing 'Kiwi':", fruits)
popped = fruits.pop()
print("After popping last element ('{}'):".format(popped), fruits)
del fruits
print("List variable deleted completely.")