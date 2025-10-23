import tensorflow as tf
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

# Load Iris dataset
iris = load_iris()
X = iris.data
y = iris.target

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Standardize features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Define parameters
learning_rate = 0.001
num_epochs = 1000
batch_size = 32
num_hidden1 = 10
num_hidden2 = 10
num_classes = 3

# Define the model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(num_hidden1, activation='relu'),
    tf.keras.layers.Dense(num_hidden2, activation='relu'),
    tf.keras.layers.Dense(num_classes)
])

# Compile the model
model.compile(optimizer=tf.optimizers.Adam(learning_rate=learning_rate),
              loss=tf.losses.SparseCategoricalCrossentropy(from_logits=True),
              metrics=['accuracy'])

# Train the model
model.fit(X_train_scaled, y_train, batch_size=batch_size, epochs=num_epochs, verbose=1)

# Evaluate the model
test_loss, test_accuracy = model.evaluate(X_test_scaled, y_test, verbose=0)
print("Test Accuracy:", test_accuracy)

