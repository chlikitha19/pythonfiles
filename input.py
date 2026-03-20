#input() = a function that prompts the user to enter data
name = input ("what is your name:")
print(f"hello {name}")
age = input("what is your age")
print(type(age))
print(age)
#age = age+1   intially it is in the string so we cannot add a number directly we should covert this string into int
#we can also intially keep int before input 

age = int(age)
age = age+1
print(age)