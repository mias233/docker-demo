try:
    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))

    if price <= 0 or quantity <= 0:
        raise ValueError("Price and quantity must be positive!")

    total = price * quantity

except ValueError as e:
    print("Error:", e)

else:
    print("Total bill:", total)

finally:
    print("Thank you for shopping!")
