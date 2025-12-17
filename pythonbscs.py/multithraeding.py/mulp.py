## process that runs parallel
## cpu bound task
## these are the multiprocessing
## parallel exeecution- multiple core of cpu

import multiprocessing

import time

def sq():
    for i in range(5):
        time.sleep(1)
        print(f"square : {i*i}")
def c():
    for i in range(5):
        time.sleep(1.5)
        print(f"cube {i*i*i}")


## create two process
p1=multiprocessing.Process(target=sq)
p2=multiprocessing.Process(target=c)
t=time.time()

## start the process
p1.start()
p2.start()

## wait for process to complete
p1.join()
p2.join()

finishedtime=time.time()-t
print("finished time")
