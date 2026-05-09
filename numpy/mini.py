import numpy as np

marks = np.array([45, 67, 89, 34, 78, 90, 56])

# average marks 
average = np.mean(marks)
print(average)

# maximum and minimum marks
max = np.max(marks)
min = np.min(marks)
print(f"Maximum marks is {max} Minimum marks is {min}")

# Print all students who scored above average
print("Above average marks ",marks[marks>average])

# Count how many students passed. (Condition: marks ≥ 40)
print(marks[marks>=40])

# Add 5 grace marks to all students
grace = marks +5
print(grace)

# Make sure marks don’t go above 100
np.clip(grace,0,100)