#*args  = allows you to pass multiple non-key arguments
#**kwargs = allows you to pass multiple keyword-arguments
#            *unpacking oeprator 

def adding(*args):
    total = 0
    for x in args :
        total = total+x
        
    print(total)
adding(1,3,4,5,6)# we can pass multiple arguments here 

print("__________________________________________________________________________---")
def name(*args):
    print(type(args))
    for arg in args:
        print(arg,end=" ")
name("my","name","is","likitha")
print()
print("------------------------------------------------------------------------------------------------")
def address(**kwargs):
    for key in kwargs.keys():
        print(key)
    for values in kwargs.values():
        print(values)
    for keys,values in kwargs.items():
        print(f"{keys}:{values}")
address(country = "india",
        mandal = "gummadidala",
        village = "bonthapally",
        pincode = "387483")


