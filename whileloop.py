#while condition = execute some code WHILE some condition is true
name = input("enter your name:")
while name == "":
    print("you did not enter your name")#it says that if you did not enter your name the condition will be repeated until you enter your name 
    #once you enter your name the loop stops 
    name = input("enter your name")
    
    
print(f"hello{name}")