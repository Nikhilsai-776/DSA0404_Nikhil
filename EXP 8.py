
import pandas as pd

# Create sales dataset
data = {
    'Product': ['Laptop', 'Mouse', 'Keyboard', 'Laptop',
                'Monitor', 'Mouse', 'Printer', 'Keyboard',
                'Headphones', 'Monitor'],
    'Quantity': [10, 25, 15, 5, 12, 20, 8, 10, 18, 15],
    'Sale_Date': ['2026-12-02', '2026-12-05', '2026-12-08',
                  '2026-12-10', '2026-12-12', '2026-12-15',
                  '2026-12-18', '2026-12-20', '2026-12-22',
                  '2026-12-25']
}

sales_data = pd.DataFrame(data)

# Convert date column
sales_data['Sale_Date'] = pd.to_datetime(sales_data['Sale_Date'])

# Find top 5 products based on total quantity sold
top_products = (
    sales_data.groupby('Product')['Quantity']
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print("Top 5 Best-Selling Products:")
print(top_products)
