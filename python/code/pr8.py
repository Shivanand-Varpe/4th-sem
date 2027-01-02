"""Demonstrate built-in functions/methods on a List in Python.

Practical 8: Use any eight built-in functions/methods on List.
"""

numbers = [40, 10, 30, 20, 50, 30]
print("Original list:", numbers)

# 1. append()
numbers.append(60)
print("1. append(60):", numbers)

# 2. insert()
numbers.insert(1, 15)
print("2. insert(1, 15):", numbers)

# 3. extend()
numbers.extend([70, 80])
print("3. extend([70, 80]):", numbers)

# 4. remove()
numbers.remove(30)
print("4. remove(30):", numbers)

# 5. pop()
popped = numbers.pop(2)
print("5. pop(2) -> {}:".format(popped), numbers)

# 6. index()
idx = numbers.index(50)
print("6. index(50):", idx)

# 7. count()
cnt = numbers.count(30)
print("7. count(30):", cnt)

# 8. sort()
numbers.sort()
print("8. sort():", numbers)

# Bonus
numbers.reverse()
print("Bonus reverse():", numbers)
print("Bonus len():", len(numbers))