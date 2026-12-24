
import numpy as np

# Sales data: Each row represents a product
# Each column represents a sale
sales_data = np.array([
    [100, 150, 200],
    [250, 300, 350],
    [400, 450, 500]
])

# Calculate average price of all products
average_price = np.mean(sales_data)

# Display the result
print("Sales Data:")
print(sales_data)

print("\nAverage Price of All Products:", average_price)
