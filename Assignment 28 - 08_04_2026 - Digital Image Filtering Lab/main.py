# Image Filter Lab using OpenCV

import cv2

# Load image (keep image in same folder)
image = cv2.imread("sample_image.jpg")

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply blur
blur = cv2.GaussianBlur(image, (5, 5), 0)

# Edge detection
edges = cv2.Canny(image, 100, 200)

# Show images
cv2.imshow("Original Image", image)
cv2.imshow("Grayscale Image", gray)
cv2.imshow("Blurred Image", blur)
cv2.imshow("Edge Detection", edges)

cv2.waitKey(0)
cv2.destroyAllWindows()