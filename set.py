fruits ={"apple","banana","grapes","coconut"}
print(dir(fruits))
print(help(fruits))
print(len(fruits))
print("pineapple"in fruits)
#we cannot index the set because it is inordered
fruits.remove("apple")
print(fruits)
fruits.add("pineapple")
print(fruits)
#we can add or  remove elements in the set but we cannot have duplicate in the set
cars = {"bmw", "benz","marcedaus","honda","honda"}
print(cars)#here there is honda 2 times it only prints single time because set doesnot include duplicates
