foods= []
prices=[]
total = 0
while True:
    food= input("enter a food to buy:")
    if food == "q":
        break
    else: 
        price= int(input("enter the price:"))
        foods.append(food)
        prices.append(price)
print("once check your order")       
        
for food in foods:
    print(food)
print("your total price is:")
for price in prices:
    total+= price
    print(total)
    