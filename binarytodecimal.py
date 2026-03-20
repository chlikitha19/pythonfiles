n =input("enter the binary number")
power = 0
number = 0

for num in reversed(n):
    num= int(num)
    word= num*(pow(2,power))
    number+=word
    power+=1
print(number)