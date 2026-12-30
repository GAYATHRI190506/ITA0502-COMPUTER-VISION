
import cv2

# Read colour image
img = cv2.imread("image.jpg")

if img is None:
    print("Image not found!")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Display both images
cv2.imshow("Colour Image", img)
cv2.imshow("Grayscale Image", gray)

# Save output
cv2.imwrite("ex-5_grayscale.jpg", gray)

cv2.waitKey(0)
cv2.destroyAllWindows()
