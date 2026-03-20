n= 5
for x in range(1,n+1):
    for y in range(1,x+1):
        print(y,end="")
    print()
    
n= 5
num= 1
for x in range(1,n+1):
    for y in range(1,x+1):
        print(num, end=" ")
        num= num+1
    print()
name = "LIKITHA"
for x in range(1,len(name)+1):
    for y in range(0,x):
        print(name[y],end=" ")
    print()