num1 = input("Enter first number: ")
num2 = input("Enter second number: ")
operation = input("Enter operation (+, -, *, /, %): ")
num1 = int(num1)
num2 = int(num2)
try:    
    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        if num2 == 0:
            raise ValueError("Cannot divide by zero.")
        result = num1 / num2
    elif operation == '%':
        if num2 == 0:
            raise ValueError("Cannot modulo by zero.")
        result = num1 % num2
    else:
        raise ValueError("Invalid operation.")
    print(f"The result is: {result}")

except ValueError as e:
    print(f"Error: {e}")