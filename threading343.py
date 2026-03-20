#mulitthreading = used to perform multiple taskes concurrently (multitasking )
# good for I/ bound tasks like reading files or fetching data form  API's 
# threading . thread(target=my_function)
import threading
import time
def walk_dog(name):
    time.sleep(4)
    print(f"you finish walking the dog{name}")
def take_out_track():
    time.sleep(1)
    print("you take out the trash")
def get_mail():
    time.sleep(5)
    print("you get the mail")
chore1 = threading.Thread(target = walk_dog,args=("brownie",))#here i included a comma just to make sense and to know python that we are writing in the tuple
chore2 = threading.Thread(target = take_out_track)
chore3 = threading.Thread(target = get_mail)
chore1.start()
chore2.start()
chore3.start()
chore1.join()
chore2.join()
chore3.join()
print("we are done girl!!")