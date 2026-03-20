fruits =["banana","apple","orange"]
vegetables =["tomato","potato","cauliflower"]
meats = ["chicken","mutton ","fish"]
groceries = [fruits,vegetables ,meats]
print(groceries[2][1])
for collection in groceries:
    print(collection)#this will print the fruits vegetables meats in different lines
for collection in groceries:
    for food in collection:
        print(food,end=" ")#this will print individual item in different line