#variablescope= where a variable is visible and accessibale 
#scope resolution = (LEGB ) local->enclosed->global->builtin
#local
def func1():
    a =1
    print(a)
def func2():
    b = 2
    #print(a) it will show an error we cant print the value of func1 in the func2
    #functions can't see insidde of others function
    print(b)
func1()
func2()
#enclosed
def func1():
    a=5
    print(a)
    def func2():
        b = 6
        print(a)
    func2()
func1()
#global
def func1():
    print(x)
def func2():
    print(x)
x = 6
func1()
func2()
#Builtin
from math import e
def func1():
    print(e)#since there are two values of e it will take the global value it should be in the order 
    # so it will not take the built in
e = 3
func1()