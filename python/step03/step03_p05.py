age = int(input("Age: "))
permit = input("Have a permit? (y/n): ")

print()
print(f"Age: {age}")
print(f"Have a permit? (y/n): {permit}")

if age >= 15 and permit.lower() == "y":
    print("You can drive with an adult.")
else:
    print("Not yet.")
