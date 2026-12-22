import sys

def main():

    print("_______________________________________")
    print("Marvellous automation script")
    print("_______________________________________")

    if(len(sys.argv) ==2 ):
        if(sys.argv[1] == "--H"):
            print("THis automation script is used to travel the directory")
        elif(sys.argv[1]== "--u" or sys.argv[1] == "--U"):
              print("plese execute the script as")
              print("python Filename.py DirectoryName ")
              print("Directory name should be absolute path")
        else:
                DirectoryName = sys.argv[1]
                print("DirectoryName name is ",DirectoryName)
        
    else:
        print("Invalid number of arguments")
        print("invalid usge or help")

    print("_______________________________________")
    print("Thank you for using script")
    print("_______________________________________")


if __name__ == "__main__":
    main()