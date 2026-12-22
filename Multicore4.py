import multiprocessing
import os
import time

def SumCube(No):
    print("Process is running with PID:",os.getpid())
    
    Sum =0
    for i in range(1,No+1):
        Sum = Sum + (i**3)
    return Sum

def main():
    Data =[10000000,20000000,3000000,4000000,5000000]
    Result = []
    start_value = time.perf_counter()

    pobj = multiprocessing.Pool()
    Result = pobj.map(SumCube,Data)
    pobj.close()
    pobj.join()

    end_value = time.perf_counter()

    print("Result is:")
    print(Result)
    print(f"Time Required:{end_value-start_value:.4f} seconds")

if __name__=="__main__":
    main()