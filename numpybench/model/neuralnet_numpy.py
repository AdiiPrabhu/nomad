
import numpy as np

class NumPyNeuralNet:
    def __init__(self, input_dim, hidden_layers, output_dim):
        layer_dims = [input_dim] + hidden_layers + [output_dim]
        self.weights = [np.random.randn(layer_dims[i], layer_dims[i+1]) * 0.01 for i in range(len(layer_dims)-1)]
        self.biases = [np.zeros((1, d)) for d in layer_dims[1:]]

    def relu(self, x):
        return np.maximum(0, x)

    def relu_deriv(self, x):
        return (x > 0).astype(float)

    def softmax(self, x):
        exps = np.exp(x - np.max(x, axis=1, keepdims=True))
        return exps / np.sum(exps, axis=1, keepdims=True)

    def forward(self, X):
        self.cache = [X]
        A = X
        for W, b in zip(self.weights[:-1], self.biases[:-1]):
            A = self.relu(np.dot(A, W) + b)
            self.cache.append(A)
        Z = np.dot(A, self.weights[-1]) + self.biases[-1]
        self.cache.append(Z)
        return self.softmax(Z)

    def backward(self, X, Y, lr=0.01):
        m = X.shape[0]
        A = self.cache[-1]
        dZ = A - Y
        grads_W, grads_b = [], []

        for i in reversed(range(len(self.weights))):
            A_prev = self.cache[i]
            dW = np.dot(A_prev.T, dZ) / m
            db = np.sum(dZ, axis=0, keepdims=True) / m
            grads_W.insert(0, dW)
            grads_b.insert(0, db)

            if i != 0:
                dZ = np.dot(dZ, self.weights[i].T) * self.relu_deriv(A_prev)

        for i in range(len(self.weights)):
            self.weights[i] -= lr * grads_W[i]
            self.biases[i] -= lr * grads_b[i]

    def accuracy(self, Y_pred, Y_true):
        return np.mean(np.argmax(Y_pred, axis=1) == np.argmax(Y_true, axis=1))
