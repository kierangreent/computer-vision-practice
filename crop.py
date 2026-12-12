import cv2
img = cv2.imread("image.jpg")
cropped = img[100:400, 200:500]
cv2.imwrite("crop.jpg", cropped)
