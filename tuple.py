this_tuple = ("apple","banana","grapes","mango ")
print(this_tuple)
#this_tuple.append("cherry") so tuple has no attribute append so if you want to add something to tuple you need to convert into list first
this_tuple =list(this_tuple)
this_tuple.insert(2,"cherry")
print(this_tuple)
this_tuple = tuple(this_tuple)
print(this_tuple)