def CheckEven(No):
    return (No % 2 ==0)
def main():
    Value = int(input("Enter no:"))
    Ret = CheckEven(Value)
    
    if(Ret == True):
        print("Number is Even")
    else:
        print("Number is odd")
if __name__ == "__main__":
    main()
