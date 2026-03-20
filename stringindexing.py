#indexing = accessing elsemnts of a sequence using [] (index operator )her we disscuss start end and step 
#[start : end :step]
aadhar_number = "639-3984-3948"
print(aadhar_number[5])
print(aadhar_number[0:4])#it prints the 4 characters from indexing 0 to 4
print(aadhar_number[4:6])
print(aadhar_number[:5])#it will consider the element before colon as the 0 and print the character from indexing 0 to 5
print(aadhar_number[5:])#it will consider the element after colon as end and prints the character from indexign 5 to end
print(aadhar_number[::3])#it prints every 3rd number
print(aadhar_number[::2])#it print every 2nd number
#if we wanted to print the last digit then the indexing starts from -1,-2,-3,-4.....
last_digit= aadhar_number[-4:]#it prints the numbers form the indexing -4 to last it prints 3948
print(f"xxx-xxx-{last_digit}")
