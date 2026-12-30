
import cv2
import matplotlib.pyplot as plt

# Read colour image
img = cv2.imread("image.jpg")

if img is None:
    print("Image not found!")
    exit()

# Split BGR channels
blue, green, red = cv2.split(img)

# Display individual channels
cv2.imshow("Blue Channel", blue)
cv2.imshow("Green Channel", green)
cv2.imshow("Red Channel", red)

# Plot histograms
plt.figure(figsize=(10, 6))

plt.subplot(3, 1, 1)
plt.hist(blue.ravel(), 256, [0, 256])
plt.title("Blue Channel Histogram")

plt.subplot(3, 1, 2)
plt.hist(green.ravel(), 256, [0, 256])
plt.title("Green Channel Histogram")

plt.subplot(3, 1, 3)
plt.hist(red.ravel(), 256, [0, 256])
plt.title("Red Channel Histogram")

plt.tight_layout()
plt.savefig("ex-6_histogram.jpg")
plt.show()

cv2.waitKey(0)
cv2.destroyAllWindows()
