name =(input("what is your name ?"))
print(len(name))
print(f"finding i from the {name} {name.find("i")}")
print(f"find the letter l from the {name}{name.find("l")}")
print(f"finding the last i from the {name}{name.rfind("i")}")



print(name.capitalize())#it capitalise the first letter of the word
print(name.upper())#it turns font into capitals 
print(name.lower())#it turns font into lower letters
print(name.isdigit())#it says if there is any numbers found it says true or false
print(name.isalpha())#it says true if there is no space between any word in name  if there is any space between like "bro code" it gives false
phone_number = (input("enter your phone number "))
print(phone_number.count("-"))
print(phone_number.replace("-","."))#it replaces - with . in your phone number
print(help(str)) 