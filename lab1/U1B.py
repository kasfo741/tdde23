#Klar

"""def max2(x,y):
    return max(x,y)
"""
def max2(x,y):
    return x if x>y else y

def max3(x,y,z):
    return max2(max2(x,y),z)

print(max2(8,4))
print(max3(3,7,9))
print(max3(1,3,2))
print(max3(3,7,9)+max2(8,4))





"""def max2(x,y):
    return x if x>y else y"""
