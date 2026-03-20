import random
import string
char = string.ascii_lowercase+string.digits+string.ascii_uppercase+string.punctuation


char= list(char)
chars = char.copy()
random.shuffle(chars)
print(f"char {char}")
print(f"chars{chars}")
word = input("enter the word you wanna change:")
changedword =""
for letter in word:
    index = char.index(letter)
    changedword +=chars[index]
print(f"orginalword:{word}")
print(f"changedword:{changedword}")