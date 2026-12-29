try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    operator = input("Enter operator (+, -, *, /): ")

    if operator not in ["+", "-", "*", "/"]:
        raise ValueError("Invalid operator!")

    if operator == "+":
        result = num1 + num2

    elif operator == "-":
        result = num1 - num2

    elif operator == "*":
        result = num1 * num2

    elif operator == "/":
        result = num1 / num2

except ValueError as e:
    print("Error:", e)

except ZeroDivisionError:
    print("Cannot divide by zero!")

else:
    print("Final result:", result)

finally:
    print("Calculator execution completed!")
