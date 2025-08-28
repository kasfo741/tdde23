import cv2
import math
import numpy as np
from cvlib import *


def cvimg_to_list(img : numpy.array) -> list[tuple]:
    """Converts a cvimg to python list"""
    return  [(img[i,k][0],img[i,k][1],img[i,k][2]) for i in range(img.shape[0]) for k in range(img.shape[1])]

def gaus_blur(x : int, y : int) -> int:
    """Creates guas blur for a spefific input"""
    if x==y==0:
        return 1.5 # Special case where it's supposed to return 1.5
    CONSTANT = 4.5 # Special constant 
    E_CONST = math.e
    PI_CONST = math.pi
    return -1/(2*PI_CONST*CONSTANT**2)*E_CONST**(-(x**2+y**2)/(2*CONSTANT**2)) # Negative gaus blur formula

def unsharp_mask(N : int) -> list[list[int]]:
    """Creates a NxN list with guas blur outputs"""
    loop_boundry = N//2 # Center the loop over 0 
    return [[gaus_blur(k,i) for k in range(-loop_boundry,loop_boundry+1)] for i in range(-loop_boundry,loop_boundry+1)]

def main() -> None:
    """Lab5a 1"""
    # plane_img = cv2.imread("plane.jpg")
    # plane_img_list = cvimg_to_list(plane_img)
    # plane_img2=rgblist_to_cvimg(plane_img_list,plane_img.shape[0],plane_img.shape[1])
    # cv2.imshow("",plane_img2)
    # cv2.waitKey(10000)
    # cv2.destroyAllWindows()
    """lab5a 2"""
    img = cv2.imread('plane.jpg')
    kernel = numpy.array(unsharp_mask(11))
    filtered_img = cv2.filter2D(img, -1, kernel)    
    cv2.imshow("filtered", filtered_img)
    cv2.waitKey(0)

if __name__ == "__main__":
    main()