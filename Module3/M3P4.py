# M3P4 - Auto discount

# Input
make = input("Enter the make: ")
model = input("Enter the model: ")
msrp = float(input("Enter the MSRP: "))
discount = float(input("Enter the discount percent as a decimal: "))

# Process
amount_off = msrp * discount
price = msrp - amount_off

# Output
print(f"Make: {make}")
print(f"Model: {model}")
print(f"MSRP: ${msrp:.2f}")
print(f"Discount percent: {discount:.2f}")
print(f"Amount off: ${amount_off:.2f}")
print(f"Discounted price: ${price:.2f}")
