a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("\nArithmetic Operations")

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
    print("Modulus:", a % b)
else:
    print("Division and modulus not possible")

print("\nComparison Operations")

print("Greater than:", a > b)
print("Less than:", a < b)
print("Equal to:", a == b)
print("Not equal to:", a != b)