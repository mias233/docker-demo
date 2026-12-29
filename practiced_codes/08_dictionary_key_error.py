try:
    student = {
        "name": "Yaswanth",
        "age": 22
    }

    print(student["marks"])

except KeyError:
    print("Requested key does not exist!")
