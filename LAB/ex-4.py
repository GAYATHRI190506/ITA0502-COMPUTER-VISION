
import cv2

# Read input image
img = cv2.imread("image.jpg")

if img is None:
    print("Error: Image not found!")
    exit()

# Rotate image by 270 degrees clockwise
rotated = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

# Display rotated image
cv2.imshow("270 Degree Clockwise Rotation", rotated)

# Save output in LAB folder
success = cv2.imwrite("ex-4_rotated_270.jpg", rotated)

if success:
    print("Image saved successfully!")
else:
    print("Error: Unable to save image!")

cv2.waitKey(0)
cv2.destroyAllWindows()
