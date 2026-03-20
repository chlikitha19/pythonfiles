answerd ={1:'a',
          2:"b",
          3:"a",
          4:"d",
          5:"c",
          6:"d"}
correctans = ["a","b","c","d","c","d"]
marks=0
list =[]
print(correctans[0])
print(correctans)
print("------------")


for keys in answerd.keys():
    
    list.append(answerd[keys])
print(list)
for num in range(len(correctans)):
    if correctans[num]==list[num]:
        marks = marks+1
    else:
        marks =marks+0
print(f"marks{marks}")
    

