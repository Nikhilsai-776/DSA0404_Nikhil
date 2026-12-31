
# Item prices and quantities
prices = [100, 200, 150, 50]
quantities = [2, 1, 3, 2]

# Discount and tax rates
discount_rate = 10
tax_rate = 5

# Calculate subtotal
subtotal = sum(p * q for p, q in zip(prices, quantities))

# Calculate discount
discount = subtotal * discount_rate / 100

# Calculate amount after discount
discounted_amount = subtotal - discount

# Calculate tax
tax = discounted_amount * tax_rate / 100

# Calculate final amount
total_cost = discounted_amount + tax

print("Subtotal:", subtotal)
print("Discount:", discount)
print("Amount After Discount:", discounted_amount)
print("Tax:", tax)
print("Final Total Cost:", total_cost)
