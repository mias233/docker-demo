try:
    price = float(input("Enter product price: "))

    if price <= 0:
        raise ValueError("Price must be greater than zero!")

    print("Product price:", price)

except ValueError as e:
    print("Error:", e)
