"""Examples of common Python operator groups."""
    a = 12
    b = 5

    print("Arithmetic operators")
    print("a + b = ", (a + b))
    print("a - b = ", (a - b))
    print("a * b = ", (a * b))
    print("a / b = ", (a / b))
    print("a // b = ", (a // b))
    print("a % b = ", (a % b))
    print("a ** b = ", (a ** b))

    print("\nRelational and logical operators")
    print("a > b = ", (a > b))
    print("a == b = ", (a == b))
    print("a != b = ", (a != b))
    print("a > 10 and b < 10 = ", (a > 10 and b < 10))
    print("a < 10 or b < 10 = ", (a < 10 or b < 10))
    print("not (a == b) = ", (not (a == b)))

    print("\nAssignment operators")
    total = a
    print("total = ", (total))
    total += b
    print("total += b = ", (total))
    total *= 2
    print("total *= 2 = ", (total))
    total -= 4
    print("total -= 4 = ", (total))

    print("\nBitwise operators")
    print("a & b = ", (a & b))
    print("a | b = ", (a | b))
    print("a ^ b = ", (a ^ b))
    print("~b = ", (~b))
    print("a << 1 = ", (a << 1))
    print("a >> 1 = ", (a >> 1))

    print("\nMembership operators")
    numbers = [2, 5, 8, 12]
    print("5 in numbers = ", (5 in numbers))
    print("7 not in numbers = ", (7 not in numbers))

    print("\nIdentity operators")
    a = [10, 20, 30]
    b = a
    c = [10, 20, 30]
    print("a is b = ", (a is b))
    print("a is c = ", (a is c))
    print("a == c = ", (a == c))
