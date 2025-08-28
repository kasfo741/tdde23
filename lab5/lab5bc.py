import numpy as np
import cv2
import random
import lab5a
from cvlib import *
from cvlib import multiply_tuple as mult_tuple
def main() -> None:

    plane_with_stars()

    #u4()

def pixel_constraint(hlow: int, hhigh: int, slow: int, shigh: int, vlow: int, vhigh: int) -> object:
    """
    Creates functions to check if a color is allowed
    """

    def is_color(pixel : tuple[int]) -> int:
        """
        Checks if the color values of a pixel is within the specified range from the outer function
        """
        if len(pixel)!=3:
            raise ValueError
        if type(pixel) != tuple:
            raise TypeError
        h,s,v = pixel
        if hlow <= h  and h <= hhigh and \
           slow <= s  and s <= shigh and \
           vlow <= v  and v <= vhigh:
            return 1
        else:
            return 0
        
    return is_color

def generator_from_image(orig_list : list[tuple[int]]) -> object:
    """Creates a function which retrives a value from a list"""
    def generator(index : int) -> tuple[int]:
        if index >= len(orig_list):
            raise IndexError('index too large')
        else:
            return orig_list[index]
    return generator


def combine_images(img_gen1 : object, img_gen2 : object, mask : list[tuple[int]], mask_func : object) -> list[tuple[int]]:
    """

    Combines 2 images 

    Input:
    mask: Image to be interpreted by the mask function
    mask_func: Returns a value between 0 and 1 for any pixel value. A value of 0 means
            means use only image 1 and a value of 1 means only use image 2. A value between
            0 and 1 means use (value)*image1 + (1-value)*image2
    img_gen1: Returns a pixel value for each pixel in an image
    img_gen2: -||-

    output: 
    A new image which is a combination of image1 and 2
    """
    try:
        img_gen1(len(mask)-1)
    except IndexError:
        print("image 1 is too small")
    try:
        img_gen2(len(mask)-1)
    except IndexError:
        print("image 2 is too small")
    
    out = []
    for index,value in enumerate(mask):
        try:
            out.append(add_tuples(mult_tuple(img_gen1(index),mask_func(value)), mult_tuple(img_gen2(index),1-mask_func(value))))
        except IndexError:
            raise RuntimeError('Indexs are out of range')
        except ValueError:
            raise RuntimeError
        except TypeError:
            raise RuntimeError("Wrong type in 'is_color' paramaters")
    return out
     
    
def plane_with_stars() -> None:
    """Lab 5B3"""
    
    # Läs in en bild
    plane_img = cv2.imread("plane.jpg")

    # Skapa ett filter som identifierar himlen
    filteR = pixel_constraint(100, 150, 50, 200, 100, 255)

    # Omvandla originalbilden till en lista med HSV-färger
    hsv_list = lab5a.cvimg_to_list(cv2.cvtColor(plane_img, cv2.COLOR_BGR2HSV))
    plane_img_list = lab5a.cvimg_to_list(plane_img)

    # Skapa en generator som gör en stjärnhimmel
    def generator1(index : int):
        val = random.random() * 255 if random.random() > 0.99 else 0
        return (val, val, val)

    # Skapa en generator för den inlästa bilden
    generator2 = generator_from_image(plane_img_list)

    # Kombinera de två bilderna till en, alltså använd himmelsfiltret som mask
    result = combine_images(generator1, generator2, hsv_list, filteR)

    # Omvandla resultatet till en riktig bild och visa upp den
    new_img = rgblist_to_cvimg(result, plane_img.shape[0], plane_img.shape[1])
    cv2.imshow('Final image', new_img)
    cv2.waitKey(10000)
    cv2.destroyAllWindows()




def u4() -> None:
    """Lab 5B4"""
    # Läs in alla bilder
    plane_img = cv2.imread("plane.jpg")
    flower_img = cv2.imread("flowers.jpg")
    gradient_img = cv2.imread("gradient.jpg")
    
    # Omvandla orginalbilderna till python listor
    plane_img_list = lab5a.cvimg_to_list(plane_img)
    flower_img_list = lab5a.cvimg_to_list(flower_img)
    gradient_img_list = lab5a.cvimg_to_list(gradient_img)

    # Skapa generatorer för de inlästa bilderna
    generator2 = generator_from_image(plane_img_list)
    generator1 = generator_from_image(flower_img_list)

    # Definera en funktion som sköter gradient
    def gradient_condition(pixel : tuple[int]):
        if pixel[0]==pixel[1]==pixel[2]:
            return pixel[0]/255
        else:
            raise ValueError("Picture isn't greyscale")
            
    
    # Kombinera de två bilderna till en, alltså använd himmelsfiltret som mask
    result = combine_images(generator1, generator2, gradient_img_list, gradient_condition)

    # Omvandla resultatet till en riktig bild och visa upp den
    new_img = rgblist_to_cvimg(result, plane_img.shape[0], plane_img.shape[1])
    cv2.imshow('Final image', new_img)
    cv2.waitKey(10000)
    cv2.destroyAllWindows()




if __name__ == "__main__":

    main()
