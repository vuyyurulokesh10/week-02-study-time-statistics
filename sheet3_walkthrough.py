"""Reproduction of the Sheet 3 hands-on walkthrough using its sample inputs."""
import numpy as np

study_hours = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0])
quiz_marks = np.array([42, 48, 55, 62, 68, 74, 81, 88])

print("Sheet 3 walkthrough reproduction")
print("Study hours:", study_hours)
print("Quiz marks:", quiz_marks)
print("Mean study hours:", np.mean(study_hours))
print("Median study hours:", np.median(study_hours))
print("Dot product:", np.dot(study_hours, quiz_marks))
print("Covariance:", np.cov(study_hours, quiz_marks, ddof=0)[0, 1])
print("Correlation:", np.corrcoef(study_hours, quiz_marks)[0, 1])

# Small-vector dot product example
vector_a = np.array([1, 2, 3])
vector_b = np.array([4, 5, 6])
print("Small vector dot product:", np.dot(vector_a, vector_b))
