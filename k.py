import time
import datetime
import pygame
def set_alarm(alarm_time):
    print(f"alarm time is set at {alarm_time}")
    is_running =True
    sound_file ="mp3file.mp3"
    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)
        if current_time == alarm_time:
            print("your time is up wakeup now!!")
            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play(-1)
            input()
            pygame.mixer.music.stop()
            print("your alarm is stopped next alarm is in 10 min")
            break
        
            
        
        time.sleep(1)
            
            
            
            
            
            
            
            
            
alarm_time = input("enter the alarm time")
set_alarm(alarm_time)