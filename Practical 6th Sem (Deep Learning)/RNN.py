import numpy as np
import tensorflow as tf

# Generate some sample data for demonstration
# Here, X_train is input data and y_train is the corresponding labels
X_train = np.random.randn(100, 10, 1)  # 100 sequences of length 10 with 1 feature
y_train = np.random.randint(0, 2, size=(100,))  # Binary labels

# Define the RNN model
model = tf.keras.Sequential([
    tf.keras.layers.SimpleRNN(64, input_shape=(10, 1)),  # 64 units with input shape (10, 1)
    tf.keras.layers.Dense(1, activation='sigmoid')  # Output layer
])

# Compile the model
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# Train the model
model.fit(X_train, y_train, epochs=10, batch_size=32)

# Make predictions
# Assuming X_test is your test data
# predictions = model.predict(X_test)
