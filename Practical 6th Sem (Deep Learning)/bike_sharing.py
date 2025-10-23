import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from keras.models import Sequential
from keras.layers import Dense

# Load the CSV file into a DataFrame
data = pd.read_csv('day.csv')

# Display the first few rows of the DataFrame
print(data.head())

# Preprocess the data
# Drop irrelevant columns: 'instant', 'dteday', 'casual', 'registered'
data = data.drop(['instant', 'dteday', 'casual', 'registered'], axis=1)

# Split the data into features (X) and target (y)
X = data.drop('cnt', axis=1)  # Features
y = data['cnt']  # Target

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Build a sample neural network model
model = Sequential()
model.add(Dense(64, activation='relu', input_shape=(X_train.shape[1],)))
model.add(Dense(32, activation='relu'))
model.add(Dense(1, activation='linear'))  # Linear activation for regression
model.compile(optimizer='adam', loss='mean_squared_error', metrics=['mse'])

# Display the model architecture
print(model.summary())

# Train the model
history = model.fit(X_train, y_train, epochs=50, batch_size=32, validation_data=(X_test, y_test))

# Evaluate the model
train_loss, train_mse = model.evaluate(X_train, y_train)
test_loss, test_mse = model.evaluate(X_test, y_test)

print("Train Loss:", train_loss)
print("Train MSE:", train_mse)
print("Test Loss:", test_loss)
print("Test MSE:", test_mse)
