"""Demonstrate the use of loop control statements in Python.

Practical 6: continue, pass, break, else
"""

# continue statement
print("continue statement:")
print("Odd numbers from 1 to 10:")
for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i, end=" ")
print()

# break statement
print("\nbreak statement:")
print("Numbers from 1 to 10 (stop at 5):")
for i in range(1, 11):
    if i == 5:
        break
    print(i, end=" ")
print()

# pass statement
print("\npass statement:")
print("Even numbers from 1 to 10:")
for i in range(1, 11):
    if i % 2 != 0:
        pass
    else:
        print(i, end=" ")
print()

# else statement with loop
print("\nelse statement with loop:")
for i in range(1, 4):
    print(i, end=" ")
else:
    print("\nLoop completed successfully (no break encountered).")

print("\nLoop with break (else will NOT run):")
for i in range(1, 4):
    if i == 2:
        break
    print(i, end=" ")
else:
    print("\nThis will not print because of break.")