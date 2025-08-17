import cv2
import numpy as np
import matplotlib.pyplot as plt

# --- 1. Create a dummy image (if you don't have one) ---
# In a real scenario, you would load your image using cv2.imread('your_image.jpg')
# For demonstration, let's create a grey image (600x800 pixels)
# You can replace this with your actual image loading:
img_path = r'C:\Users\Oren\Documents\OZS\Simulation 10M\Detected retical image_M5.Png'
img = cv2.imread(img_path)

#If loading an actual image, always check if it loaded successfully:
if img is None:
    print(f"Error: Could not load image from {img_path}. Please check the path.")
    exit()

# Create a grey image for demonstration purposes (height, width, channels)
width, height = 800, 600
#img = np.zeros((height, width, 3), dtype=np.uint8)
#img.fill(150) # Make it grey instead of black for better visibility of colors

# --- 2. Define your coordinates ---
# Remember: In OpenCV, coordinates are (x, y) where x is the column (horizontal)
# and y is the row (vertical). The origin (0,0) is typically at the top-left corner.
x_coordinate = 400
y_coordinate = 400

# --- 3. Define the dot (circle) properties ---
radius = 10         # Size of the circle in pixels
color = (0, 0, 255) # BGR format for OpenCV: (Blue, Green, Red). This combination makes it bright red.
thickness = 10      # -1 means the circle will be filled. Use a positive number (e.g., 2) for just an outline.

# --- 4. Draw the circle on the image ---
# The cv2.circle() function draws the circle.
# It takes: (image_to_draw_on, center_coordinates_tuple, radius, color_tuple, thickness)
marked_img = cv2.circle(img.copy(), (int(x_coordinate), int(y_coordinate)), radius, color, thickness)
# --- 5. Display the image ---
# Matplotlib expects images in RGB format, but OpenCV reads them as BGR.
# We convert it here so the colors appear correctly in the plot.
plt.imshow(cv2.cvtColor(marked_img, cv2.COLOR_BGR2RGB))
plt.title(f"Spot marked at ({x_coordinate}, {y_coordinate})")
plt.axis('off') # Hide the axes for a cleaner image display
plt.show()

# --- Optional: Save the image with the marked spot ---
# If you want to save the modified image, uncomment the line below:
# cv2.imwrite('image_with_marked_spot.jpg', marked_img)
# print("Image with marked spot saved as 'image_with_marked_spot.jpg'")