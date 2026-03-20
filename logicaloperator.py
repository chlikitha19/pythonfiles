#logical operators = evaluate conditions (or and not)
#and = both the conditions must be true
#or = atleast one condition must be true
#not = inverts the condition like(not False , not True)


temperature = int(input())
is_raining = True
if temperature >=25 and not is_raining:
    print("it is sunny but it is not raining")
elif temperature<=25 and not is_raining:
    print('it is not sunny and is not raining')
elif temperature<=25 and is_raining:
    print("it is raining")
else:
    print("it is sunny and raining")