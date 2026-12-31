
import pandas as pd

# Create order DataFrame
data = {
    'Customer_ID': [101, 102, 101, 103, 102, 101],
    'Order_Date': ['2026-01-05', '2026-01-10',
                   '2026-02-15', '2026-02-20',
                   '2026-03-05', '2026-03-15'],
    'Product_Name': ['Laptop', 'Mouse', 'Keyboard',
                     'Laptop', 'Mouse', 'Keyboard'],
    'Order_Quantity': [1, 2, 3, 2, 4, 1]
}

order_data = pd.DataFrame(data)

# Convert order date into datetime
order_data['Order_Date'] = pd.to_datetime(order_data['Order_Date'])

# 1. Total orders by each customer
customer_orders = order_data.groupby('Customer_ID').size()

# 2. Average order quantity for each product
average_quantity = order_data.groupby('Product_Name')['Order_Quantity'].mean()

# 3. Earliest and latest order dates
earliest_date = order_data['Order_Date'].min()
latest_date = order_data['Order_Date'].max()

print("Customer-wise Total Orders:")
print(customer_orders)

print("\nAverage Order Quantity:")
print(average_quantity)

print("\nEarliest Order Date:", earliest_date.date())
print("Latest Order Date:", latest_date.date())
