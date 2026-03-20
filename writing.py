#python writing files (.txt,.json,.csv)
employees=["roshan","rohan","amit","anand"]
file_path="C:\\Users\\chlik\\OneDrive\\Desktop\\output.txt"
with open(file_path,"a") as file:
    for employee in employees:
        file.write("\n"+employee)
    
    print(f"txt file {file_path} was created")
    #when you keep a it will append the already existing file
        # if you want to keep the appended word in the new line \n will be added 
    #when you keep w it will create a file
    # when you keep x it will show an error if the file already exsits
txt_data="i hate burger"
file_path="C:\\Users\\chlik\\OneDrive\\Desktop\\output.txt"
with open(file_path,"a") as file:
    file.write("\n"+txt_data)