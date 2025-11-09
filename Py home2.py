# Program to swap three numbers
print("Enter three numbers to swap:")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

print("\nBefore swapping:")
print(f"First number = {a}")
print(f"Second number = {b}")
print(f"Third number = {c}")

# Swapping using temporary variable
temp = a
a = b
b = c
c = temp

print("\nAfter swapping:")
print(f"First number = {a}")
print(f"Second number = {b}")
print(f"Third number = {c}")