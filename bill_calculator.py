```python
# Week 2 Assignment: Simple Bill Calculator

# Ask the user to enter the price and quantity
price = float(input("Enter the price of one item: "))
quantity = int(input("Enter the quantity you want: "))

# Calculate the total cost
total = price * quantity

# Display the final bill using an f-string
print("\n========== BILL SUMMARY ==========")
print(f"{quantity} items at {price:.2f} each = {total:.2f}")
print("Thank you for using my bill calculator!")
print("==================================")
```