
import pandas as pd

# Create property dataset
data = {
    'Property_ID': [101, 102, 103, 104, 105, 106],
    'Location': ['Chennai', 'Bangalore', 'Chennai',
                 'Hyderabad', 'Bangalore', 'Chennai'],
    'Bedrooms': [3, 5, 4, 6, 2, 5],
    'Area': [1200, 2500, 1800, 3000, 1000, 2200],
    'Listing_Price': [5000000, 8000000, 6500000,
                      9000000, 4000000, 7500000]
}

property_data = pd.DataFrame(data)

# 1. Average listing price in each location
average_price = property_data.groupby('Location')['Listing_Price'].mean()

# 2. Count properties with more than four bedrooms
count_properties = (property_data['Bedrooms'] > 4).sum()

# 3. Property with the largest area
largest_property = property_data.loc[property_data['Area'].idxmax()]

print("Average Listing Price by Location:")
print(average_price)

print("\nProperties with More Than 4 Bedrooms:")
print(count_properties)

print("\nProperty with Largest Area:")
print(largest_property)
