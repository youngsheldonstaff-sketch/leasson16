def total(bill, tip):
    total= bill*(1+0.01*tip)
    total = round(total,2)
    print ("please pay $", total)

total(100,17)