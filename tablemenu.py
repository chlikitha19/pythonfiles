menu = {"chips":200,
        "fries":100,
        "pizza":250,
        "burger":300,
        "rolls":200,
        "shewarma":100,
        "roti":100,
        "momos":80,
        "panipuri":90,
        "chanafries":150,
        "cutlett":50}
print("----------------------menu-----------------------------")
list=[]
price = 0
items = menu.items()
for keys,values in menu.items():
    print(f"                     {keys}:{values}")
print("--------------------------------------------------------")
for items in menu.items():
    item =input("what is your order:")
    if item == "quit":
        print("your order is noted")
        break
    elif menu.get(item) is not None:
        print(item)
        list.append(item)
        price += menu[item]
    else:
        print("this is not in the list")
      
for order in list:
    print(order,end=" ")
print()
print("-------price-------")
print(f"total price : {price}")

    
