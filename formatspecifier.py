#format specifiers = {value : flags} format a value based pn that flags are inserted
price1 = 3.14535
price2 = -34.34353
price3 = 34533.343
#print(price1:.2f) #prints upto 2 floating points

#print(price3:.2f) we cannot use  like this 
# we should definetly use the format function or f string in  format specifiers
print(f"{price1:.2f}")
#or
print("{:.2f}".format(price1))#prints upto 2 decimal places
print(f"{price1:010}")#it will print the 10 indexed number by keeping 0's before
print(f"{price2:010}")
print(f"{price3:010}")
print(f"{price1:>10}")#it will print the numbers to right aligined like every number ends correct position in right
print(f"{price2:>10}")
print(f"{price3:>10}")
print(f"{price1:<10}")#it will print the numbers to left aligined like every number starts correctly.
print(f"{price2:<10}")
print(f"{price3:<10}")
print(f"{price1:^10}")#it will print the numbers correcly in the middle 
print(f"{price2:^10}")
print(f"{price3:^10}")
print(f"{price1:+}")#it will print + in front of the positive number and - on the negative number
print(f"{price2:+}")
print(f"{price3:+}")
print(f"{price1:,}")#it will print the , if there is 4 numbers it will seperate the thousand like 3000 it makes 3,000
print(f"{price2:,}")
print(f"{price3:,}")


