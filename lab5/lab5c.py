import lab5bc
import lab5b

def main():
    """Code executes from here"""
    testing_no_exep()
    test_generator_from_image_exepetion()
    test_pixel_constraint_exepetion()
    test_combine_images_exeptions()
    print('Success')
    pass

def testing_no_exep() -> None:
    """Tests all the functions without error handling """
    test_pixel_constraint_no_exep()
    test_generator_from_image_no_exep()
    # mask funtionen i test fallen är '(lambda x:1 if x==(0,0,0) else 0)' om inget annat anges
    test_combine_images([(25,43,67),(11,12,13)],[(123,456,789),(234,166,69)],[(0,0,0),(100,100,100)],[(25,43,67),(234,166,69)]) # testa funktionen fungerar
    test_combine_images([(25,43,67),(11,12,13)],[(123,456,789),(234,166,69)],[(0,0,0),(0,0,0)],[(25,43,67),(11,12,13)]) # testa med lite annan data för mask funktionen
    print('Success')
    pass



def test_pixel_constraint_no_exep() -> None:
    """Tests the pixel_constraint function without Error handling"""
    assert lab5b.pixel_constraint(0,100,0,255,0,50)((100,100,100)) == 0 # testa ett fall där det ska returnera noll
    assert lab5b.pixel_constraint(0,100,0,255,0,50)((100,100,49)) == 1 # testa ett fall där det ska returnera ett
    assert lab5b.pixel_constraint(0,100,0,100,0,100)((100,100,0)) == 1 # Edge case med värden som är på gränsen till okej
    print("pixel_constraint tests passed")
    pass



def test_generator_from_image_no_exep() -> None:
    """Tests generator_from_image function without Error handling"""
    assert lab5b.generator_from_image([(1,2,3),(0,0,0)])(0) == (1,2,3) # testa med 0 index
    assert lab5b.generator_from_image([(0,0,0),(3,2,1)])(1) == (3,2,1) # testa med annat index
    assert lab5b.generator_from_image([(0,0,0),(0,0,0),(1,2,3)])(2) == (1,2,3) # testa med listor som är större än 2 element 
    print("generator_from_image tests passed")
    pass


def test_combine_images(gen1_list : list, gen2_list: list, mask_list: list, result: int) -> None:
    """Test combine images function with the input data"""
    # Simplifierat fall då mask funktionen returnerar 1 om värdet i 'mask_list' är (0,0,0) och annars 0
    assert lab5bc.combine_images(lab5b.generator_from_image(gen1_list), lab5b.generator_from_image(gen2_list), mask_list, (lambda x:1 if x==(0,0,0) else 0)) == result
    pass

def test_pixel_constraint_exepetion() -> None:
    """Tests the Error handling in pixel_constraint.

    Cases include:

    If the datatype is the right one
    
    If it's the right length.  
    """
    try:
        assert lab5bc.pixel_constraint(0,255,0,255,0,255)((100,100,100,100)) == 1
    except ValueError: # testa om rätt längd på tuple
        print("Tupple wrong length")
    try:
        assert lab5bc.pixel_constraint(0,100,0,255,0,50)([100,100,100]) == 0
    except TypeError: # testa om det är en tuple
        print("pixel isn't a tupple")
    pass


def test_generator_from_image_exepetion() -> None:
    """Test generator_from_image with error handling.

    Shows that it throws an exception when the index is to large
    """
    try:
        assert lab5bc.generator_from_image([(0,0,0),(0,0,0)])(3) == (0,0,0)
    except IndexError as e:
        print(f"{e}")
    pass

def test_combine_images_exeptions() -> None:
    """Test combine_images with Error handling.
    
    Test that all errors are caught from the inner functions.
    """
    try:
        """Test if image size exception works"""
        lab5bc.combine_images(lab5bc.generator_from_image([(0,0,0),(0,0,0),(0,0,0)]),
                                lab5bc.generator_from_image([(1,1,1),(1,1,1)]),[(0,0,0),(0,0,0),(0,0,0)],
                                lab5bc.pixel_constraint(0,100,0,100,0,100)) # Testa om en av bilderna är för små
    except IndexError as e:
        print(f"IndexError caught. {e} in inner function")
    try:
        """Test if datatype exception works"""
        lab5bc.combine_images(lab5bc.generator_from_image([(0,0,0),(0,0,0),(0,0,0)]), 
                                lab5bc.generator_from_image([(1,1,1),(1,1,1),(1,1,1)]),
                                [(0,0,0),(0,0,0),[0,0,0]],
                                lab5bc.pixel_constraint(0,100,0,100,0,100)) # Testa om datatypen som passars in i pixel_constraint är rätt
    except TypeError as e:
        print(f"TypeError caught. {e} ")
    try:
        """Test if tuple arg in pixel_constraint has the correct length"""
        lab5bc.combine_images(lab5bc.generator_from_image([(0,0,0),(0,0,0),(0,0,0)]), 
                                lab5bc.generator_from_image([(1,1,1),(1,1,1),(1,1,1)]),
                                [(0,0,0),(0,0,0),(0,0,0,0)],
                                lab5bc.pixel_constraint(0,100,0,100,0,100)) # Testa om Tuple som passeras in i pixel_constraint har rätt längd 
    except ValueError as e:
        print(f"ValueError caught. {e}")
    pass


if __name__ == "__main__":
    main()




