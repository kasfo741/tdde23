#Klar
def div_by_three(input):
    print(input, "divided by 3 eqauls", input/3)
    return input%3==0
    
is_integer = div_by_three(7)
print(is_integer)