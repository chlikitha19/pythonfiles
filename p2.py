import os
filename = "C:\\Users\\chlik\\OneDrive\\Desktop\\game.py"
if os.path.exists(filename):
    print(f"your path exists at {filename}")
    if os.path.isfile(filename):
        print("it is a file")
    elif os.path.isdir(filename):
        print("it is a directory")
    else:
        print("it is not a file not a dir")
else:
    print("this file doesn't exists")