import json
employee={
    "name":"karthik",
    "age":23,
    "job":"developer"
}
filepath="C:\\Users\\chlik\\OneDrive\\Desktop\\writingjsonfolder.json"
with open(filepath,'w')as file:
    json.dump(employee,file,indent=3)
print(f"josn file is created at the location {filepath}")