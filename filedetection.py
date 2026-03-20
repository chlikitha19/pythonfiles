import os
file_path = "C:\\Users\\chlik\\OneDrive\\Desktop\\game.py\\spinrow.py"
if os.path.exists(file_path):
    print(f"{file_path} exists")
    if os.path.isfile(file_path):
        print("this is a file")
    elif os.path.isdir(file_path):
        print("this is a directory")
    else:
        print("this is not a fiele or dir")
else:
    print("this file doesn't exists")