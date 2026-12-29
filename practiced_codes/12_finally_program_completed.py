try:
    number = 10
    result = number / 2
    print(result)

except ZeroDivisionError:
    print("Error occurred!")

finally:
    print("Program completed!")
