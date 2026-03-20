#python reading file =(.txt,.json,.csv)
file_path ="C:\\Users\\chlik\\OneDrive\\Desktop\\output.txt"
with open(file_path,"r") as file:
    content = file.read()
    print(content)
import json    
filepath ="C:\\Users\\chlik\\OneDrive\\Desktop\\writingjsonfolder.json"
with open(filepath,"r") as file:
    content = json.load(file)
    print(content)
import csv
filepat= "C:\\Users\\chlik\\OneDrive\\Desktop\\writing.csv"
with open(filepat,"r") as file:
    content = csv.reader(file)
    for line in content:
        print(line)
