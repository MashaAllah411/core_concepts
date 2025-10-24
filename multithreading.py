import threading
import time

def red():
    time.sleep(8)
    print("red")
    

def green():
    time.sleep(4)
    print("green")
    

def yellow():
    time.sleep(1)
    print("yellow")
    


event1=threading.Thread(target=red)
event2=threading.Thread(target=green)
event3=threading.Thread(target=yellow)

event1.start()
event2.start()
event3.start()

event1.join()
event2.join()
event3.join()

print("Stop in the name of law")


