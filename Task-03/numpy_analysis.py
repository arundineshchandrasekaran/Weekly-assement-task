
import numpy as np

# Marks of 4 students in 3 subjects
marks = np.array([
    [80, 75, 90],
    [65, 70, 85],
    [90, 88, 95],
    [55, 60, 70]
])

# Print marks
print("Student Marks:")
print(marks)

# Print array shape
print("\nArray Shape:")
print(marks.shape)

# Calculate average marks of each student
student_avg = np.mean(marks, axis=1)

print("\nStudent Averages:")
print(student_avg)

# Calculate average marks of each subject
subject_avg = np.mean(marks, axis=0)

print("\nSubject Averages:")
print(subject_avg)

# Add 5 grace marks to all subjects
grace_marks = marks + 5

print("\nMarks After Adding 5 Grace Marks:")
print(grace_marks)

# Calculate weighted scores
weights = np.array([0.3, 0.3, 0.4])

weighted_scores = np.dot(marks, weights)

print("\nWeighted Scores:")
print(weighted_scores)
