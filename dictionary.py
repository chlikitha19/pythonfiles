#dictionary = a collection of {key:value}pairs
#ordered and changeable .no duplicates
capitals ={"USA":"washington DC",
           "china":"beijing",
           "india":"newdelhi",
           "southkorea":"seoul"}
print(dir(capitals))
#print(help(capitals))
print(capitals.get("USA"))
print(capitals.get("india"))
print(capitals.get("japan" ))#this is not present in the given dictionary so this will give none
capitals.update({"france":"paris"})
print(capitals)
capitals.update({"USA":"washington"})
print( capitals)
capitals.pop("china")#will remove china from the dictionary
print(capitals)
capitals.popitem()#ythe last one will be removed form the list
print(capitals)
keys= capitals.keys()
print(keys)
for keys in capitals.keys():
    print(keys)
values = capitals.values()
print(values)
items= capitals.items()
print(items)
for keys,values in capitals.items():
    print(f"{keys}:{values}")
for keys in capitals.keys():
    print(capitals[keys])#this prints the keys of the value