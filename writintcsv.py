import csv
employees=[["name","age","job"],
           ["spongbob",30,"cook"],
           ["ramu",45,"manager"],
           ["nandu",32,"teamleader"]]
file_path ="C:\\Users\\chlik\\OneDrive\\Desktop\\writing.csv"
with open(file_path ,"w") as file:
    writer= csv.writer(file)
    for row in employees:
        writer.writerow(row)
print(f"your csv writing file is created at the location {file_path}")