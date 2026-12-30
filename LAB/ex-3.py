
import cv2

# Read input image
img = cv2.imread("image.jpg")

if img is None:
    print("Error: Image not found!")
    exit()

# Resize dimensions
width = 400
height = 300

# Nearest Neighbour interpolation
nearest = cv2.resize(img, (width, height),
                     interpolation=cv2.INTER_NEAREST)

# Bilinear interpolation
bilinear = cv2.resize(img, (width, height),
                      interpolation=cv2.INTER_LINEAR)

# Bicubic interpolation
bicubic = cv2.resize(img, (width, height),
                     interpolation=cv2.INTER_CUBIC)

# Display images
cv2.imshow("Nearest Neighbour", nearest)
cv2.imshow("Bilinear", bilinear)
cv2.imshow("Bicubic", bicubic)

# Save images in LAB folder
cv2.imwrite("ex-3_nearest.jpg", nearest)
cv2.imwrite("ex-3_bilinear.jpg", bilinear)
cv2.imwrite("ex-3_bicubic.jpg", bicubic)

cv2.waitKey(0)
cv2.destroyAllWindows()

print("All resized images saved successfully!")
