try:
    a = 20
    b = 5

    result = a / b

except ZeroDivisionError:
    print("Cannot divide by zero!")

else:
    print("Calculation successful!")
    print("Result:", result)
