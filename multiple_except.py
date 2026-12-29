try:
    age = int(input("Enter your age: "))

    print("Your age is:", age)

except ValueError:
    print("Please enter a valid age!")

except TypeError:
    print("Invalid data type!")
