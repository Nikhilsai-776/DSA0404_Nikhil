
import numpy as np

# Fuel efficiency of car models (MPG)
fuel_efficiency = np.array([25, 30, 35, 40, 45])

# Calculate average fuel efficiency
average_efficiency = np.mean(fuel_efficiency)

# Compare two car models
car1 = fuel_efficiency[0]
car2 = fuel_efficiency[4]

# Calculate percentage improvement
improvement = ((car2 - car1) / car1) * 100

print("Fuel Efficiency:", fuel_efficiency)
print("Average Fuel Efficiency:", average_efficiency, "MPG")
print("Percentage Improvement:", improvement, "%")
