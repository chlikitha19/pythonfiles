#iterable = an object /collecton that can return its elements own at a time,allowing it to be iterated over in a loop
list =[1,2,3,4,6]
for x in reversed(list):
    print(x,end=" ")
print()
tuple = (1,2,3,4,5)
for y in reversed(tuple):
    print(y,end=" ")
print()
name = "ch likitha"
for character in name:
    print(character,end=" ")
print()    
my_dictionary = {"a":1,"b":2,"c":3}
for keys,values in my_dictionary.items():
    print(f"{keys}:{values}")
    
    