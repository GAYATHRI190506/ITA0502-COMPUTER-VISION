
import cv2

# Read input image
img = cv2.imread("image.jpg")

if img is None:
    print("Image not found!")

else:
    # Rotate images
    img90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
    img180 = cv2.rotate(img, cv2.ROTATE_180)
    img270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

    # Display images
    cv2.imshow("90 Degree Rotation", img90)
    cv2.imshow("180 Degree Rotation", img180)
    cv2.imshow("270 Degree Rotation", img270)

    # Save output images directly in LAB folder
    cv2.imwrite("ex-1_rotated_90.jpg", img90)
    cv2.imwrite("ex-1_rotated_180.jpg", img180)
    cv2.imwrite("ex-1_rotated_270.jpg", img270)

    print("All rotated images saved successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
