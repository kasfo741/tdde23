import numpy as np
import cv2
import random
import lab5a
import cvlib
from cvlib import *

def main() -> None:

    #u1()
    #input()
    #u2()
    #input()
    #u3()
    #input()
    #u4()


def u1() -> None:
    """Lab 5B1"""
    hsv_plane = cv2.cvtColor(cv2.imread("plane.jpg"), cv2.COLOR_BGR2HSV)
    plane_list = lab5a.cvimg_to_list(hsv_plane)

    is_sky = pixel_constraint(100, 150, 50, 200, 100, 255)
    sky_pixels = list(map(lambda x: x * 255, map(is_sky, plane_list)))

    cv2.imshow('sky', greyscale_list_to_cvimg(sky_pixels, hsv_plane.shape[0], hsv_plane.shape[1]))
    cv2.waitKey(10000)
    cv2.destroyAllWindows()

def u2() -> None:
    """Lab 5B2"""
    orig_img = cv2.imread("plane.jpg")
    orig_list = lab5a.cvimg_to_list(orig_img)

    generator = generator_from_image(orig_list)

    new_list = [generator(i) for i in range(len(orig_list))]

    cv2.imshow('original', orig_img)
    cv2.imshow('new', rgblist_to_cvimg(new_list, orig_img.shape[0], orig_img.shape[1]))
    cv2.waitKey(10000)
    cv2.destroyAllWindows()


def u3() -> None:
    """Lab 5B3"""
    # Läs in en bild
    plane_img = cv2.imread("plane.jpg")

    # Skapa ett filter som identifierar himlen
    filteR = pixel_constraint(100, 150, 50, 200, 100, 255)

    # Omvandla originalbilden till en lista med HSV-färger
    hsv_list = lab5a.cvimg_to_list(cv2.cvtColor(plane_img, cv2.COLOR_BGR2HSV))
    plane_img_list = lab5a.cvimg_to_list(plane_img)

    # Skapa en generator som gör en stjärnhimmel
    def generator1(index : int) -> tuple[int]:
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
    def gradient_condition(pixel : tuple[int]) -> float:
        """Mask function for lab 5B4"""
        if pixel[0]==pixel[1]==pixel[2]:
            return pixel[0]/255
            
    # Kombinera de två bilderna till en, alltså använd himmelsfiltret som mask
    result = combine_images(generator1, generator2, gradient_img_list, gradient_condition)

    # Omvandla resultatet till en riktig bild och visa upp den
    new_img = rgblist_to_cvimg(result, plane_img.shape[0], plane_img.shape[1])
    cv2.imshow('Final image', new_img)
    cv2.waitKey(10000)
    cv2.destroyAllWindows()


def pixel_constraint(hlow : int, hhigh : int, slow : int, shigh : int, vlow: int, vhigh : int) -> object:
    """
    Creates functions to check if a color is allowed
    
    Inputs:
    low lower bound for constraints
    high upper bound for constraints
    
    output:
    Function that checks if pixel is in a color range
    """
    def is_color(pixel : tuple[int]) -> int:
        """
        Checks if the color values of a pixel is within the specified range from the outer function
        """
        h,s,v = pixel
        if hlow <= h  and h <= hhigh and \
           slow <= s  and s <= shigh and \
           vlow <= v  and v <= vhigh:
            return 1
        else:
            return 0
    return is_color


def generator_from_image(orig_list : list[tuple]) -> object:
    """Creates a lambda function which retrives a value from a list"""
    return lambda index : orig_list[index]


def combine_images(image_generator1 : object, image_generator2 : object, mask : list[tuple[int]], gradient_condition : object) -> list[tuple[int]]:
    """
    Combines 2 images 

    Images are represented by lists of BGR tuples, which are scaled acording to a scaling factor 'gradient_condition(mask)' before being added together. 

    Input:
    mask: Image to be interpreted by the gradient_condition function
    gradient_condition: Returns a value between 0 and 1 for any pixel value. A value of 0 means
            means use only image 1 and a value of 1 means only use image 2. A value between
            0 and 1 means use (value)*image1 + (1-value)*image2
    image_generator1: Returns a pixel value for each pixel in an image
    image_generator2: -||-

    output: 
    A new image which is a combination of image1 and 2
    """
    return [cvlib.add_tuples(
            cvlib.multiply_tuple(image_generator1(index),gradient_condition(value)), # First image
            cvlib.multiply_tuple(image_generator2(index),1-gradient_condition(value))) # Second image
            for index,value in enumerate(mask)]





if __name__ == "__main__":

    main()
