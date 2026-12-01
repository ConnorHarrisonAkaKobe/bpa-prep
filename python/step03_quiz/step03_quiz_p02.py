age = int(input("Age: "))

if age < 12:
    print("Ticket price: $5")
elif age >= 65:
    print("Ticket price: $6")
else:
    print("Ticket price: $10")
