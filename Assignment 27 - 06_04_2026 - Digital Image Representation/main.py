# Image as Numbers Assignment

from PIL import Image
import numpy as np

# Load image (put image in same folder)
image = Image.open("sample_image.jpg")   # replace with your image name

# Convert to numpy array
image_array = np.array(image)

# Print details
print("Image Shape:", image_array.shape)
print("\nPixel Values (first 5 rows):\n", image_array[:5])
print("\nNumber of Channels:", image_array.shape[2] if len(image_array.shape) == 3 else 1)