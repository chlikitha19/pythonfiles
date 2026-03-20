#for loop = execute a block of clde a fixed number of times 
#you can iterate over a range, strings,sequence,etc
for x in reversed(range(1,10)):#reversed function is used to reverse the iteration
    print(x)
print("happy new year")
for x in range(1,10):
    print(x)
for x in range(1,10,2):#this makes the iteration from 1 to 9 but excepts 2s
    print(x)
credit_card = "234-2322887-82938-948"
for x in credit_card:
    print(x)