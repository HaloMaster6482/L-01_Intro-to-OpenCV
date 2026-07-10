import cv2

image = cv2.imread('apple.jpg')
grey_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
resized_image = cv2.resize(grey_image, (224, 224))

cv2.imshow("Processed image", resized_image)

key_press = cv2.waitKey(0)

if key_press == ord("s"):
    cv2.imwrite("greyscale-resized-apple.jpg", resized_image)
else: 
    print("Image not saved")

cv2.destroyAllWindows()

print(f"Processed Image Dimensions: {resized_image.shape}")