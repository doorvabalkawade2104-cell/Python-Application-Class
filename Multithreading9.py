import time
import threading
def SumEven(No):
    print("Tid of SumEven Thread is :",threading.get_ident())
def SumOdd(No):
    print("Tid of SumOdd Thread is :",threading.get_ident())

def main():
   print("Tid of main Thread is :",threading.get_ident())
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