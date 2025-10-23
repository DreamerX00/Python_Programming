import tensorflow as tf

# Generate some sample data
true_values = tf.constant([1.0, 0.0, 0.0])  # Example true values
predicted_values = tf.constant([0.7, 0.2, 0.1])  # Example predicted values

# Binary Cross Entropy Loss
bce_loss = tf.keras.losses.BinaryCrossentropy()
bce_result = bce_loss(true_values, predicted_values)
print("Binary Cross Entropy Loss:", bce_result.numpy())

# Categorical Cross Entropy Loss
cce_loss = tf.keras.losses.CategoricalCrossentropy()
cce_result = cce_loss(true_values, predicted_values)
print("Categorical Cross Entropy Loss:", cce_result.numpy())

# Mean Squared Error Loss
mse_loss = tf.keras.losses.MeanSquaredError()
mse_result = mse_loss(true_values, predicted_values)
print("Mean Squared Error Loss:", mse_result.numpy())

# Huber Loss
huber_loss = tf.keras.losses.Huber()
huber_result = huber_loss(true_values, predicted_values)
print("Huber Loss:", huber_result.numpy())

# Hinge Loss
hinge_loss = tf.keras.losses.Hinge()
hinge_result = hinge_loss(true_values, predicted_values)
print("Hinge Loss:", hinge_result.numpy())
