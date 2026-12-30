
import cv2
import os

# LAB folder path
folder = r"C:\Users\Madaraboina Gayathri\OneDrive\Desktop\ITA0502-CV\LAB"

# Read input image
img = cv2.imread(os.path.join(folder, "image.jpg"))

if img is None:
    print("Error: image.jpg not found!")
    exit()

# Original dimensions
height, width = img.shape[:2]

# Rotate by 180 degrees
rotated = cv2.rotate(img, cv2.ROTATE_180)

# Save rotated image
output_path = os.path.join(folder, "ex-8_rotated_180.jpg")
success = cv2.imwrite(output_path, rotated)

if success:
    print("Image saved successfully!")
    print("Saved at:", output_path)
else:
    print("Error: Image not saved!")

# Verify dimensions
new_height, new_width = rotated.shape[:2]

print("Original Dimensions:", width, "x", height)
print("Output Dimensions:", new_width, "x", new_height)

cv2.imshow("180 Degree Rotated Image", rotated)

cv2.waitKey(0)
cv2.destroyAllWindows()
