import cv2

# Load the pre-trained face detection model
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Load the image
image = cv2.imread('image.jpeg')

# Adjust image height and width
desired_height = 800
desired_width = 600


# Resize the image
image = cv2.resize(image, (desired_width, desired_height))

# Convert the resized image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Adjust image contrast (optional)
alpha = 1.5  # Contrast control (1.0-3.0)
beta = 0    # Brightness control (0-100)

adjusted_image = cv2.convertScaleAbs(gray, alpha=alpha, beta=beta)

# Detect faces in the adjusted image
faces = face_cascade.detectMultiScale(adjusted_image, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

# Draw rectangles around the detected faces
for (x, y, w, h) in faces:
    cv2.rectangle(image, (x, y), (x+w, y+h), (0,183,221), 2)

# Display the output image
cv2.imshow('Face Detection', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
