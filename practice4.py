l1=[2,3,4]
l2=[3,8,8]
list= []
carry = 0
for num in range(len(l1)):
    sum = l1[num]+l2[num]+carry
    if sum>=10:
        sum-=10
        carry =1
    else :
        carry =0
    list.append(sum)
    
if carry:
    list.append(carry)    

    
    
print(list)