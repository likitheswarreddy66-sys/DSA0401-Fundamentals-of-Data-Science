import numpy as np

student_scores = np.array([
    [85, 90, 78, 88],
    [75, 80, 85, 70],
    [90, 95, 88, 92],
    [80, 85, 90, 82]
])

subjects = ["Math", "Science", "English", "History"]

average = np.mean(student_scores, axis=0)

print("Average Marks:", average)

highest = np.argmax(average)

print("Highest Average Subject:", subjects[highest])
print("Highest Average Marks:", average[highest])