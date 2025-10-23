import warnings
import numpy as np
from keras.models import Sequential
from keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, InputLayer
from keras.utils import to_categorical
from scikeras.wrappers import KerasRegressor
from sklearn.model_selection import GridSearchCV

# Define the CNN model function
def create_model(optimizer='adam'):
    model = Sequential()
    model.add(InputLayer(shape=(64, 64, 3)))  # Updated input layer with 'shape'
    model.add(Conv2D(32, (3, 3), activation='relu'))
    model.add(MaxPooling2D(pool_size=(2, 2)))
    model.add(Flatten())
    model.add(Dense(128, activation='relu'))
    model.add(Dense(2, activation='softmax'))  # Changed output size to 2 for one-hot encoding
    model.compile(optimizer=optimizer, loss='categorical_crossentropy', metrics=['accuracy'])
    return model

# Generate sample data
# This is just a placeholder, replace it with your actual data loading and preprocessing code
X_train = np.random.randn(1000, 64, 64, 3)  # Example: 1000 samples, each of size 64x64x3
y_train = np.random.randint(2, size=(1000,))  # Example: Binary labels (0 or 1) for each sample

# Convert labels to one-hot encoded format
y_train = to_categorical(y_train, num_classes=2)  # Assuming binary classification

# Define the parameter grid for hyperparameter tuning
param_grid = {
    'batch_size': [32, 64],
    'epochs': [10, 20],
    'optimizer': ['adam', 'rmsprop']
}

# Suppress specific warnings
with warnings.catch_warnings():
    warnings.filterwarnings("ignore", message="``build_fn`` will be renamed to ``model``", category=UserWarning)

    # Create the KerasRegressor
    model = KerasRegressor(build_fn=create_model)

    # Perform grid search for hyperparameter tuning
    grid = GridSearchCV(estimator=model, param_grid=param_grid, n_jobs=-1)
    grid_result = grid.fit(X_train, y_train)

# Print the best parameters and accuracy
print("Best: %f using %s" % (grid_result.best_score_, grid_result.best_params_))
