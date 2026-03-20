#nestedloop = a loop with in another loop (outer , inner)
#outer loop:
#    inner loop:
for x in range (3):#outer loop executes the inner loop for 3 times
    for  x in range (1,10):
       print(x, end=" ")#this makes huge difference like it will print in the same line with gaps in between
    
    print()#seperated the innerloop into different lines
    