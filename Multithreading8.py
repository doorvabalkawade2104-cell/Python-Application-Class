import time
import threading
def SumEven(No):
    Sum=0
    for i in range(2,No,2):
        Sum =Sum +i
    print("Summation of even :",Sum)
#1+3+5+7+9=25
def SumOdd(No):
    Sum=0
    for i in range(1,No,2):
        Sum =Sum +i
    print("Summation of odd :",Sum)

def main():
   start_time=time.perf_counter()
   t1 = threading.Thread(target=SumEven,args=(10000000,))
   t2 = threading.Thread(target=SumOdd,args=(10000000,))
   t1.start()
   t2.start()
   t1.join()
   t2.join()
   end_time=time.perf_counter()
   print(f"Time required is:{end_time-start_time:.5f} seconds")
   
if __name__ == "__main__":
    main()