from functools import reduce

def ChcekEven(No):
    return (No %2==0)

def Increment(No):
    return No+1

def Addition(No1,No2):
    return No1+No2

def main():
    Data = [13,12,8,10,11,20]
    print("Input data is",Data)

    Fdata = list(filter(ChcekEven,Data))

    print("Data after filter:",Fdata)

    MData = list(map(Increment,Fdata))

    print("Data after map:",MData)

    RData = reduce(Addition,MData)

    print("Data After Reduce:",RData)
if __name__ == "__main__":
    main()