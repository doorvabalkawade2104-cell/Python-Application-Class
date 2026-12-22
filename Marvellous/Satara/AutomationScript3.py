import sys

def main():

    if(len(sys.argv) ==2 ):
        if(sys.argv[1] == "--H"):
            print("Help")
        elif(sys.argv[1]== "--U"):
              print("Usage")
        else:
                DirectoryName = sys.argv[1]
                print("DirectoryName name is ",DirectoryName)
        
    else:
        print("Invalid number of arguments")
        print("invalid usge or help")

if __name__ == "__main__":
    main()