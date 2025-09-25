
# Take two numbers as input from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Perform arithmetic operations
print("\n--- Arithmetic Operations ---")
print(f"Addition: {num1} + {num2} = {num1 + num2}")
print(f"Subtraction: {num1} - {num2} = {num1 - num2}")
print(f"Multiplication: {num1} * {num2} = {num1 * num2}")

# Handle division by zero
if num2 != 0:
    print(f"Division: {num1} / {num2} = {num1 / num2}")
    print(f"Floor Division: {num1} // {num2} = {num1 // num2}")
    print(f"Modulus: {num1} % {num2} = {num1 % num2}")
else:
    print("Division, floor division, and modulus: Cannot divide by zero.")

print(f"Exponentiation: {num1} ** {num2} = {num1 ** num2}")
 