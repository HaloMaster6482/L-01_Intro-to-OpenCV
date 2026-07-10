import cv2
from colorama import Fore, init

init(autoreset=True)

image = cv2.imread('apple.jpg')

cv2.namedWindow("Loaded Image")
cv2.resizeWindow("Loaded Image", 800, 500)

cv2.imshow("Loaded Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()

print(f"{Fore.Yellow}Image Dimensions: {image.shape}")