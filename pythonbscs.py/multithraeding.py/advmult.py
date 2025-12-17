## multithraeding with thread pool executer

from concurrent.futures import ThreadPoolExecutor
import time 

def pn(num):
    time.sleep(1)
    return f"number{num}"
nums=[1,2,3,4,5]
with ThreadPoolExecutor(max_workers=3) as executor:
    ress=executor.map(pn,nums)
for res in ress:
    print(res)