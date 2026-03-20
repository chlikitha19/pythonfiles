#Decorator = a function that extends the behavior of another function 
# w/o modifying the base function 
# pass the base funciton as an argument to the decorator

def decorator_function(func):                            #creating a decorator with name decorator_function or use any thing
    def wrapper():                                    #
        print("these is before execution")
        func()
        print("these is after execution")
    return wrapper    
def anotherdecorator_function(func):
    def wrapper():
        print("these is another code")
        func()
    return wrapper

@decorator_function
@anotherdecorator_function
def say_hello():
    print("hello , hi")

#here decorator is used because @decorator_function makes code the function say_hello as decorator_function(say_hello)  func 

@decorator_function
def get_icecream():
    print("here is your icecream")
get_icecream()
say_hello()