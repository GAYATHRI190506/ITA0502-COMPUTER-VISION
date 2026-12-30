
import cv2
import os

# LAB folder path
folder = r"C:\Users\Madaraboina Gayathri\OneDrive\Desktop\ITA0502-CV\LAB"

# Read input image
img = cv2.imread(os.path.join(folder, "image.jpg"))

if img is None:
    print("Error: image.jpg not found!")
    exit()

height, width = img.shape[:2]

# Resize images
half = cv2.resize(img, (width // 2, height // 2))
twice = cv2.resize(img, (width * 2, height * 2))

# Save images
save1 = cv2.imwrite(os.path.join(folder, "ex-7_half.jpg"), half)
save2 = cv2.imwrite(os.path.join(folder, "ex-7_twice.jpg"), twice)

print("Half image saved:", save1)
print("Double image saved:", save2)

print("Original:", width, "x", height)
print("Half:", half.shape[1], "x", half.shape[0])
print("Double:", twice.shape[1], "x", twice.shape[0])

cv2.imshow("Original Image", img)
cv2.imshow("Half Size", half)
cv2.imshow("Double Size", twice)

cv2.waitKey(0)
cv2.destroyAllWindows()
