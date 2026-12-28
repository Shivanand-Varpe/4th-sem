"""Demonstrate common Python conditional statements."""

number = int(input("Enter a number: "))
if number > 0:
    print("The number is positive.")

if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")

if number > 0:
    print("The number is positive.")
elif number < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

if number >= 0:
    if number == 0:
        print("The number is zero.")
    else:
        print("The number is positive and non-zero.")
else:
    print("The number is negative.")