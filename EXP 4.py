
import numpy as np

# Quarterly sales data
sales_data = np.array([50000, 60000, 75000, 90000])

# Calculate total sales
total_sales = np.sum(sales_data)

# Calculate percentage increase
percentage_increase = ((sales_data[3] - sales_data[0]) /
                       sales_data[0]) * 100

print("Quarterly Sales:", sales_data)
print("Total Annual Sales:", total_sales)
print("Percentage Increase:", percentage_increase, "%")
