import numpy as np
import matplotlib.pyplot as plt

# Define different activation functions
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def relu(x):
    return np.maximum(0, x)

def tanh(x):
    return np.tanh(x)

def softmax(x):
    exp_vals = np.exp(x - np.max(x, axis=1, keepdims=True))
    return exp_vals / np.sum(exp_vals, axis=1, keepdims=True)

# Generate input data
x = np.linspace(-10, 10, 100)

# Apply activation functions
sigmoid_output = sigmoid(x)
relu_output = relu(x)
tanh_output = tanh(x)
softmax_output = softmax(np.array([x, x * 0.5]))

# Plot the results
plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.plot(x, sigmoid_output)
plt.title('Sigmoid Activation')

plt.subplot(2, 2, 2)
plt.plot(x, relu_output)
plt.title('ReLU Activation')

plt.subplot(2, 2, 3)
plt.plot(x, tanh_output)
plt.title('Tanh Activation')

plt.subplot(2, 2, 4)
plt.plot(x, softmax_output.T)
plt.title('Softmax Activation')

plt.tight_layout()
plt.show()
