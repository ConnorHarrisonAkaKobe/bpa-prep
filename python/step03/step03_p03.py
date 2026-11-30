number = int(input("Enter a Number: "))

if number == 0:
    description = "Zero"
elif number <= 0:
    description = "Negative"
elif number >= 0:
    description = "Postive"


print(f"{description}")
