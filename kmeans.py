
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

X = load_iris().data

def kmeans(X, k):
    centroids = X[np.random.choice(len(X), k, replace=False)]

    for i in range(100):
        distances = np.linalg.norm(X[:, None] - centroids, axis=2)
        labels = np.argmin(distances, axis=1)
        centroids = np.array([X[labels == j].mean(axis=0) for j in range(k)])

    return centroids, labels

k = 3
centroids, labels = kmeans(X, k)

for i in range(k):
    plt.scatter(X[labels == i, 0], X[labels == i, 1],
                c=['r', 'g', 'b'][i], label=f'Cluster {i+1}')

plt.scatter(centroids[:, 0], centroids[:, 1],
            marker='x', c='black', label='Centroids')

plt.title('K-Means Clustering on Iris Dataset')
plt.xlabel('Sepal Length')
plt.ylabel('Sepal Width')
plt.legend()
plt.show()
