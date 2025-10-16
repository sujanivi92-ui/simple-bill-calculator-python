# Program: Total Bill Calculator with Tax

# Get user input
item_name = input("Enter the item name: ")
price = float(input("Enter the item price: $"))
quantity = int(input("Enter the quantity: "))
tax_rate = float(input("Enter tax rate (in %): "))

# Calculate total
subtotal = price * quantity
tax_amount = subtotal * (tax_rate / 100)
total = subtotal + tax_amount

# Display formatted bill
print("\n========== BILL DETAILS ==========")
print(f"Item Name  : {item_name}")
print(f"Unit Price : ${price:.2f}")
print(f"Quantity   : {quantity}")
print(f"Subtotal   : ${subtotal:.2f}")
print(f"Tax ({tax_rate:.1f}%) : ${tax_amount:.2f}")
print("----------------------------------")
print(f"Total Bill : ${total:.2f}")
print("==================================")
