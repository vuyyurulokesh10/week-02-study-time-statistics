"""
Week 02: Study-time Statistics
Data is synthetic and created for this assignment.
Run: python main.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parent
df = pd.read_csv(BASE / "study_data.csv")
study_hours = df["study_hours"].to_numpy(dtype=float)
quiz_marks = df["quiz_marks"].to_numpy(dtype=float)

print("WEEK 02 - STUDY-TIME STATISTICS")
print("--------------------------------")
print("Study hours:", study_hours.tolist())
print("Quiz marks :", quiz_marks.tolist())
print(f"Mean: {np.mean(study_hours):.4f}")
print(f"Median: {np.median(study_hours):.4f}")
print(f"Population variance (ddof=0): {np.var(study_hours, ddof=0):.4f}")
print(f"Sample variance (ddof=1): {np.var(study_hours, ddof=1):.4f}")
print(f"Population standard deviation: {np.std(study_hours, ddof=0):.4f}")
print(f"Sample standard deviation: {np.std(study_hours, ddof=1):.4f}")
print(f"Dot product: {np.dot(study_hours, quiz_marks):.4f}")
print(f"Population covariance: {np.cov(study_hours, quiz_marks, ddof=0)[0, 1]:.4f}")

# Correlation needs non-zero variation in both variables.
if np.std(study_hours) == 0 or np.std(quiz_marks) == 0:
    print("Correlation: undefined (one vector has zero standard deviation)")
else:
    print(f"Pearson correlation: {np.corrcoef(study_hours, quiz_marks)[0, 1]:.4f}")

# Outlier experiment: replace the last study-hour value (5) with 25.
outlier_hours = study_hours.copy()
outlier_hours[-1] = 25.0
print("\\nOUTLIER TEST (last value changed from 5 to 25)")
print(f"Original mean / median / population variance: "
      f"{np.mean(study_hours):.4f} / {np.median(study_hours):.4f} / {np.var(study_hours):.4f}")
print(f"Outlier mean / median / population variance: "
      f"{np.mean(outlier_hours):.4f} / {np.median(outlier_hours):.4f} / {np.var(outlier_hours):.4f}")

# Constant-vector test: correlation is undefined when standard deviation is zero.
constant_hours = np.full(8, 5.0)
if np.std(constant_hours) == 0:
    print("Constant vector test: standard deviation = 0; correlation is undefined.")
else:
    print("Constant vector correlation:", np.corrcoef(constant_hours, quiz_marks)[0, 1])

# Standardize x and y to make the two learning rates comparable and stable.
x = (study_hours - np.mean(study_hours)) / np.std(study_hours)
y = (quiz_marks - np.mean(quiz_marks)) / np.std(quiz_marks)

def gradient_descent(x, y, learning_rate, iterations=500):
    w, b = 0.0, 0.0
    losses = []
    n = len(x)
    for _ in range(iterations):
        error = (w * x + b) - y
        losses.append(np.mean(error ** 2))
        dw = (2 / n) * np.sum(error * x)
        db = (2 / n) * np.sum(error)
        w -= learning_rate * dw
        b -= learning_rate * db
    final_loss = np.mean((w * x + b - y) ** 2)
    return w, b, losses, final_loss

results = {}
for rate in (0.01, 0.1):
    w, b, losses, final_loss = gradient_descent(x, y, rate)
    results[rate] = losses
    print(f"\\nLearning rate {rate}: w={w:.4f}, b={b:.4f}, final loss={final_loss:.8f}")

plt.figure(figsize=(8, 5))
for rate, losses in results.items():
    plt.plot(range(1, len(losses) + 1), losses, label=f"Learning rate = {rate}")
plt.xlabel("Iteration")
plt.ylabel("Mean Squared Error (standardized data)")
plt.title("Gradient Descent: Loss vs Iteration")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
output_dir = BASE / "outputs"
output_dir.mkdir(exist_ok=True)
plt.savefig(output_dir / "loss_vs_iteration.png", dpi=160)
print("\\nSaved graph to outputs/loss_vs_iteration.png")
