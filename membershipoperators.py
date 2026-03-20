#membership operator = used to test whether a value oor variable is found in a sequence 
#                      (string .listm tuple,set,or dicitonary)
#                       1.in
#                       2.not in 
word ="apple"
letter = input("guess a letter in word :")
if letter in word :
    print(f"{letter} is in the word")
else:
    print(f"{letter} is not found")
#you can also write like this
if letter not in word :
    print(f"{letter} not found")
else:
    print(f"{letter} in the word")