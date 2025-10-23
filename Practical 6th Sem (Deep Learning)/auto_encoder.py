from sklearn.datasets import load_digits
from sklearn.preprocessing import MinMaxScaler
import numpy as np
from keras.layers import Input, Dense
from keras.models import Model

# Load sample data
digits_data = load_digits()
X = digits_data.data
y = digits_data.target

# Normalize the data
scaler = MinMaxScaler()
X_normalized = scaler.fit_transform(X)

# Define the autoencoder architecture
input_dim = X_normalized.shape[1]  # Dimensionality of input data
encoding_dim = 32  # Dimensionality of the encoded representation

# Encoder
input_layer = Input(shape=(input_dim,))
encoded = Dense(encoding_dim, activation='relu')(input_layer)

# Decoder
decoded = Dense(input_dim, activation='sigmoid')(encoded)

# Create autoencoder model
autoencoder = Model(input_layer, decoded)

# Compile the model
autoencoder.compile(optimizer='adam', loss='binary_crossentropy')

# Train the autoencoder
autoencoder.fit(X_normalized, X_normalized,
                epochs=50,
                batch_size=256,
                shuffle=True)

# After training, you can use the encoder and decoder separately if needed
encoder = Model(input_layer, encoded)
encoded_data = encoder.predict(X_normalized)

# If you want to see the reconstructed data
reconstructed_data = autoencoder.predict(X_normalized)
