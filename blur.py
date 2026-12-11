import cv2
img = cv2.imread("image.jpg")
blurred = cv2.GaussianBlur(img, (15, 15), 0)
cv2.imshow("Blurred", blurred)
cv2.waitKey(0)
