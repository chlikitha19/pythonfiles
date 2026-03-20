#list comprehensions=a concise way to create lists in python 
#                     comapct and easier to readd than traditional loops
#                      [expression for value in iterable if conditions]
double =[]
for x in range (1,11):
    x=x*2
    double.append(x)
print(double)
# instead of doing it we can #
double =[x*2 for x in range (1,11)]
print(double)
# if you wanted to make all the letters in the list in the uppercase
fruits = ["mango","apple","banana","grapes"]
fruits=[fruits.upper() for fruits in fruits]
print(fruits)
print("_______________________________________________________________________________")
numbers = [1,2,-3,-3,3,3,4,5,-98989]
positive_number =[x for x in numbers if x>=0] # since we need an expression we are not gonna x in a expressed way we keep x
print(positive_number)
negative_number  = [y for y in numbers if y<=0]
print(negative_number)
even_number = [z for z in numbers if z%2==0]
print(even_number)
odd_numbers =[k for k in numbers if k%2!=0]
print(odd_numbers)