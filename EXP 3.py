
import numpy as np

# Create a NumPy array
# Columns: Bedrooms, Square Footage, Sale Price

house_data = np.array([
    [2, 1000, 150000],
    [3, 1500, 200000],
    [4, 1800, 250000],
    [5, 2200, 300000],
    [6, 2500, 350000],
    [5, 2000, 320000],
    [3, 1400, 180000],
    [7, 3000, 450000]
])

# Select houses with more than 4 bedrooms
selected_houses = house_data[house_data[:, 0] > 4]

# Extract sale prices
sale_prices = selected_houses[:, 2]

# Calculate average sale price
average_price = np.mean(sale_prices)

# Display the results
print("Houses with more than 4 bedrooms:")
print(selected_houses)

print("\nSale Prices:")
print(sale_prices)

print("\nAverage Sale Price:", average_price)
