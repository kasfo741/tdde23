def factorial(num):
    if num>0:
        return num*int(factorial(num-1))
    else:
        return 1

def range_product(nmin,nmax):
    if nmax>nmin:
        return nmax*int(range_product(nmin,nmax-1))
    else:
        return 1

def choose(nn,kk):
    if nn-kk<kk:    
        exit_val = int(range_product(kk,nn))//int(factorial(nn-kk))
    else:
        exit_val = int(range_product(nn-kk,nn))//int(factorial(kk))
    return exit_val

"""x=choose(1000,4)

y=661715556065930365627163346132458831897321703017638669364788134708891795956726411057801285583913163781806953211915554723373931451847059830252175887712457307547649354135460619296383882957897161889636280577155889117185
print(x)
if x==y:
    print("happy")
else:
    print("Fail")

"""