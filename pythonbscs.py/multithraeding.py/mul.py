## multithreading
## when to  use it
## i/o boun task : tasks that spends more time waitinf for i/o operation
#3 concurrent execution: when you want to improve throughput oy ut application

import threading
import time

def pn():
    for i in range(5):
        time.sleep(2)
        print(f"number:{i}")
def pl():
    for l in "abcde":
        time.sleep(2)
        print(f"letter{l}")
if __name__="_main_":
## craeting two threads

 t1=threading.Thread(target=pn)
 t2=threading.Thread(target=pl)

 t=time.time()
## starting the thread
 t1.start()
 t2.start()

## wait for the threads to complete
 t1.join()
 t2.join()
 finishedtime=time.time()-t
 print("finished time")