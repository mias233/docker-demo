try:
    marks = int(input("Enter your marks: "))

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")

except ValueError as e:
    print("Error:", e)

else:
    print("Your marks:", marks)

finally:
    print("Marks checking completed!")
