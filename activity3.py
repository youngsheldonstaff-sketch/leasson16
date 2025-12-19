def factorial(x):
    """this is a recursive function """
    if x==1 or x==0:
        return 1
    else:
        return x*factorial(x-1)
    
print (factorial.__doc__)
print (factorial (5))
print (factorial (30))
print (factorial (4))
print (factorial (100))
print (factorial (0))