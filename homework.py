def shutdown():
    n = input ("do you want to shutdown your computer? (y/n)")
    if n == "y":
        return "shutdown"
    elif n == "n":
        return "shutdown cancelled"
    else:
        return "error: invalid input"

    
print (shutdown())