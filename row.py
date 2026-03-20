import random
def spinrow():
    symbols =["😒","😊","😁"]
    list =[]
    for x in range(0,3):
        list.append(random.choice(symbols))
    return list
row =spinrow()
print(row)