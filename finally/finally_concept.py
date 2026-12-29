try:
    name = input("Enter your name: ")

    print("Hello", name)

except Exception:
    print("Something went wrong!")

finally:
    print("Thank you!")
