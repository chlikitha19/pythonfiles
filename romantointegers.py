roman = { 
         'I' : 1,
         'V' : 5,
         'X' : 10,
         'L' : 50,
         'C' : 100,
         'D' : 500,
         'M' : 1000}
s = "MCXIV"
total = 0 
prev_value = 0
for number in reversed(s):
    value = roman[number]
    if value < prev_value:
        total = total - value
    else:
        prev_value = value
        total = total +value
print(total)
        