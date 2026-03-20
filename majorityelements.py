number = [2,2,2,2,2,4,5,2,6]

i=len(set(number))
n = len(number)
count = 0
for num in number:
    if num!= set(number):
        count = n-i
        
print(count)
    
