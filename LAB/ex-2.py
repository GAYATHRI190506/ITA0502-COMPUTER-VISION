
import cv2

# Read input image
img = cv2.imread("image.jpg")

if img is None:
    print("Error: Image not found!")
    exit()

# Select rectangular region
roi = cv2.selectROI("Select Region", img, False)

x, y, w, h = roi

if w == 0 or h == 0:
    print("No region selected!")
    exit()

# Copy selected region
selected = img[y:y+h, x:x+w].copy()

# Paste position
paste_x = 50
paste_y = 50

# Adjust size if region exceeds image boundaries
paste_w = min(w, img.shape[1] - paste_x)
paste_h = min(h, img.shape[0] - paste_y)

# Paste copied region
img[paste_y:paste_y+paste_h,
    paste_x:paste_x+paste_w] = selected[:paste_h, :paste_w]

# Display output
cv2.imshow("Original and Pasted Image", img)

# Save output directly in LAB folder
success = cv2.imwrite("ex-2_output.jpg", img)

if success:
    print("Image saved successfully!")
else:
    print("Error: Unable to save image!")

cv2.waitKey(0)
cv2.destroyAllWindows()
