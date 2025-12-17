import multiprocessing
import math
import sys
import time


sys.set_int_max_str_digits(100000)

## function to compute factorila
def cf(n):
    print(f"computer factorial {n}")
    r=math.factorial(n)
    print(f" {n} is {r}")
    return r
if __name__=="__main__":
    ns=[5000,60200,700,5000]
    st=time.time()
    ## craete a pool of watre process
    with multiprocessing.Pool() as pool:
        rs=pool.map(cf,ns)
    end_time=time.time()
    print(f"results {rs}")
    print(f"time taken:{end_time-st} seconds")