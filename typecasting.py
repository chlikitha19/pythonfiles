#typecasting = the process of converting a variable from one data type to another str(),int(),float(),bool() 
name = "bro"
age = 18
gpa = 9.00
is_student= False
print(type(age))
gpa = int(gpa)      #by keeping int datatyoe in front gpa which is in float converted to int
age = float(age)
print(age)
print(gpa)
print(type(age))
name=bool(name)
print(name)       #when any string is converted to boolean that it always print true unless there is any word if there is no word present than it will give false
print(type(name))
age = str(age)       #convertion of float into string
print(age)
print(type(age))   # if i add a number to a float which is in the form of string it will give an error so 
age= age+"1"      #we should definately add double quotes to add string we should not add like this age = age+1 gives error

print(age)