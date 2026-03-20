rows = 6
for x in range(1,rows+1):
    print("*"*x)
print()

total = 6
for x in range(total,0,-1):
    print("*"*x)
print()

number = 6
for x in range(1,total+1):
    print(" "*(number-x)+"*"*(2*x-1)) 