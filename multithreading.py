import threading
import time
def numbers():
    
    for num in range (1,5):
        print(num)
        time.sleep(1)
def names():
    
    for name in ("hari","niya","manu","riya"):
        print(name)
        time.sleep(1)
    
thread1 = threading.Thread(target = numbers)
thread2 = threading.Thread(target = names)
thread1.start()
thread2.start()
thread1.join()
thread2.join()
print("these are our class students with rollno")