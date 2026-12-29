try:
    marks = int(input("Enter your marks: "))

except ValueError:
    print("Please enter numbers only!")

else:
    print("Your marks are:", marks)
    print("Input accepted successfully!")
