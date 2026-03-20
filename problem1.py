number = [3,7,6]
digits = len(number)
for n in range(digits-1,-1,-1):
    if number[n]<9:
        number[n]=number[n]+1
        break
    else:
        number[n] = 0
else:
    number.insert(0,1)
print(number)
