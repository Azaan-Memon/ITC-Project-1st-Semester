import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

hours = np.array([1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5,
                  6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5, 10, 10.5])
marks = np.array([28, 33, 35, 41, 44, 43, 52, 55, 57, 63,
                  62, 69, 71, 74, 80, 79, 85, 88, 90, 94])

X = hours.reshape(-1, 1)
y = marks

model = LinearRegression()
model.fit(X, y)

predicted = model.predict(X)
print(f"Equation: marks = {model.coef_[0]:.2f} * hours + {model.intercept_:.2f}")
print(f"R2 score: {r2_score(y, predicted):.3f}")
print(f"Mean absolute error: {mean_absolute_error(y, predicted):.2f} marks")

try:
    study = float(input("Enter hours studied: "))
    if not 0 <= study <= 24:
        raise ValueError
except ValueError:
    raise SystemExit("Please enter a number from 0 to 24.")

result = float(np.clip(model.predict([[study]])[0], 0, 100))
print(f"Predicted final exam marks: {result:.1f} / 100")

line_x = np.linspace(0, max(hours.max(), study), 100).reshape(-1, 1)
plt.scatter(X, y, color="blue", label="Actual marks")
plt.plot(line_x, np.clip(model.predict(line_x), 0, 100),
         color="red", label="Regression line")
plt.scatter([study], [result], color="green", s=120, marker="*",
            label="Your prediction", zorder=3)
plt.title("Hours Studied vs Final Exam Marks")
plt.xlabel("Hours studied")
plt.ylabel("Final exam marks")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("regression_plot.png")
plt.show()