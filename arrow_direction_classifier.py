import numpy as np
import cv2
import math
from matplotlib import pyplot as plt

img = cv2.imread('arrow8.jpg')

crop1 = img[ :,:math.ceil(img.shape[1]/2)]
crop2 = img[:,math.ceil(img.shape[1]/2):]

gray1 = cv2.cvtColor(crop1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(crop2, cv2.COLOR_BGR2GRAY)

corners1 = cv2.goodFeaturesToTrack(gray1, 200,0.1, 10,blockSize = 1)
corners2 = cv2.goodFeaturesToTrack(gray2,200, 0.1, 10,blockSize = 1)

corners1 = np.int8(corners1)
corners2 = np.int8(corners2)

if (len(corners1)> len(corners2)):
    print("Left Arrow")
else:
    print("Right Arrow")

plt.imshow(img), plt.show()
