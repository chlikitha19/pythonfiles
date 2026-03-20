#collection  = singel "variable " used to store multiple values 
#list =[] ordered adnd changeable.Duplicates ok 
#set ={}unordered and immutable, but add/re,pve ok. no duplicates
#Tuple =()ordered and unchangeable , Duplicates ok.FASTER
fruits = ["apple","banana","orange","grapes"]
print(fruits)
print(fruits[0])
for x in fruits:
    print(x)
print(dir(fruits))
print(len(fruits))
print("apple" in fruits)#to find if there is in the list
fruits[0]= "pineapple"
for x in fruits:
    print(x)
fruits.append("pineapple")#to add pineapple to list
fruits.remove("grapes")#to remove an item from the list
print(fruits)
fruits.insert(0,"avacado")#to insert an item at given placce
print(fruits)
fruits.sort()#alphabetical order
print(fruits)
fruits.reverse()#it wont get in alphabetical reverse order but as we placed sort before this it is already in alpahbetical order so if u wnat it in the alpahbetical order than place sort before
print(fruits)
print(fruits.index("pineapple"))
print(fruits.count("pineapple"))#counts how many pineapples are there
fruits.clear()
print(fruits)#clears all the elements

