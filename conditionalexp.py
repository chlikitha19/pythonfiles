#conditional expression is one line shortcut for ifelse statement
#print or assign one of thwo values based on a conditon
# X if condition else Y
num = int(input("enter your number"))
print("positive " if num >0 else "negative")
result = "fraction" if num /2 !=0 else "divisible by 2"
print(result)

