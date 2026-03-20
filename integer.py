n= input()
try:
 x = float(n)
 if x.is_integer():
    print(True)
 else : 
    print(False)
except ValueError:
    print(False)