
import matplotlib.pyplot as plt

# Monthly sales data
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [10000, 15000, 12000, 18000, 22000, 25000]

# Create Line Plot
plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker='o', linestyle='-', label='Sales')

plt.title("Monthly Sales - Line Plot")
plt.xlabel("Months")
plt.ylabel("Sales Amount")
plt.grid(True)
plt.legend()
plt.show()

# Create Bar Plot
plt.figure(figsize=(8, 5))
plt.bar(months, sales)

plt.title("Monthly Sales - Bar Plot")
plt.xlabel("Months")
plt.ylabel("Sales Amount")
plt.show()
