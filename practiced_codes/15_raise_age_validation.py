try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise ValueError("You are under 18!")

    print("You are eligible!")

except ValueError as e:
    print("Error:", e)
