
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report
from collections import Counter

iris = load_iris()
X, y = iris.data, iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=1)

def predict(x):
    distances = [np.linalg.norm(x - t) for t in X_train]
    indices = np.argsort(distances)[:3]
    labels = y_train[indices]
    return Counter(labels).most_common(1)[0][0]

y_pred = np.array([predict(x) for x in X_test])

print('Accuracy: %.4f' % np.mean(y_pred == y_test))
print("Predictions:", iris.target_names[y_pred])

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))
