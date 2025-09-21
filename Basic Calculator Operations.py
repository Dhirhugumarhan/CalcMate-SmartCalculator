
def add_numbers(a, b):
    return a + b

def subtract_numbers(a, b):
    return a - b

def multiply_numbers(a, b):
    return a * b

def divide_numbers(a, b):
    if b == 0:
        return "Error: Division by zero not allowed"
    return a / b

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))


print("Addition:", add_numbers(a, b))
print("Subtraction:", subtract_numbers(a, b))
print("Multiplication:", multiply_numbers(a, b))
print("Division:", divide_numbers(a, b))
