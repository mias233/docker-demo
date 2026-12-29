try:
    marks = int(input("Enter your marks: "))

except ValueError:
    print("Enter valid marks!")

else:
    print("Your marks:", marks)
    print("Input accepted!")
