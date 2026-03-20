import mymodule


print("Imported from:", mymodule.__file__) 
print("Available items:", dir(mymodule))    
print(mymodule.pi)
print(mymodule.square(4))
print(mymodule.cube(5))
print(mymodule.areaofcircle(3))
print(mymodule.parameterofcircle(3))