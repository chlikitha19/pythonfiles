n = int(input())
decimal = ""
while n!=0:
    lastnumber = n%2
    n = n//2
    lastnumber = str(lastnumber)
    decimal = decimal+lastnumber
for num in reversed(decimal):
 print(num,end="")
 