#default arguments=  a default value for certain parameters 
#                        default is used when that argument is omitted make your function more flexible 
#                          reduces # of arguments 1. positional 2.default 3.keyword 4.arbitrary
def net_price(list_price ,discout=0 ,tax=0.05):
    return list_price *(1-discout) * (1+tax)
print(net_price(1000)) #sometimes many of the shops doesnot provide discount so we can make a default discount with out need to ask an argument by passing 
#an argument in the parameter so now we need to give only 2 arguments 
#if your not passing any argument and for discount and wantted to display the default argument than the tax should in front of the discount 
#we can also give argument for the discount even though you have mentioned in the default argument it will take the argument you have mentioned instead of taking default argument
print("-----------------------------------------------------------------------------")
import time 
#def count(start,end):
def count(end,start = 0):
    for x in range(start,end):
     
        print(x)
        time.sleep(1)
    print("your time is done!!")
#count(0,10) as we know the start time is 0 we necessarly no need to pass the argument we can give the default argument so we can't keep the start first if we wanna give a default argument so we need to shift the start and end positions
count(10)