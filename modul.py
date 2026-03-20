# module  = a file containing code you want to include in your porgrma use "import"to include
            # a module (built in or your own) usefult to break up a large progrma reusable separate files
print(help("modules"))
import math

print(f"{math.pi:.2f}")
from math import pi
print(pi)
from math import e 
print(e)
a,b,c,d,e = 1,2,3,4,5
print(a**e)# it will take 1^5 it will not take the imported value of e unless you mentioned as math.e
print(b**math.e)