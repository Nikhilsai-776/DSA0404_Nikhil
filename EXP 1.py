
import numpy as np

# Student marks: Math, Science, English, History
student_scores = np.array([
    [85, 90, 78, 88],
    [75, 80, 85, 70],
    [90, 95, 88, 92],
    [80, 85, 90, 85]
])

# Calculate average marks of each subject
averages = np.mean(student_scores, axis=0)

# Display subject-wise averages
subjects = ["Math", "Science", "English", "History"]

print("Average Marks:")
for subject, avg in zip(subjects, averages):
    print(subject, ":", avg)

# Find subject with highest average
highest_index = np.argmax(averages)

print("\nSubject with Highest Average:",
      subjects[highest_index])
print("Highest Average:", averages[highest_index])
