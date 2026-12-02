
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def logistic_regression(X, y):
    weights = np.zeros(X.shape[1])

    for i in range(5000):
        h = sigmoid(X @ weights)
        gradient = X.T @ (h - y) / len(y)
        weights -= 0.1 * gradient

    return weights

iris = load_iris()
X = iris.data[:, :2]
y = (iris.target != 0) * 1

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

weights = logistic_regression(X_train, y_train)
y_pred = sigmoid(X_test @ weights) > 0.5

print("Accuracy:", np.mean(y_pred == y_test))

plt.scatter(X_train[:, 0], X_train[:, 1], c=y_train)

x = np.linspace(X_train[:, 0].min(), X_train[:, 0].max(), 100)
plt.plot(x, -weights[0] * x / weights[1])

plt.title("Logistic Regression Decision Boundary")
plt.xlabel("Sepal Length")
plt.ylabel("Sepal Width")
plt.savefig("plot.png")
plt.show()
