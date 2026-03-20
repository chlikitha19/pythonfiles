operator = input("enter an operator you like :")
num1 = int(input("enter the first number:"))
num2 = int(input("enter the second number :"))
if operator == "+":
    print (num1+num2)
elif operator == "-":
    print(num1-num2)
elif operator == "*":
    print(num1*num2)
elif operator== "/":
    print(num1/num2)

else:
    print("give valid operator input")
    
