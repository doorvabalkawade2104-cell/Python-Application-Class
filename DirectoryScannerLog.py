import sys
import os


def DirectoryScanner(DirectoryPath):
     
    print("Files from the directory are:")
     
    fobj = open("MarvellousLog.txt","w")

    fobj.write("Marvellous automation script \n")
    fobj.write("Files from the directory are: \n")
    for FolderName, SubFolder,Filename in os.walk(DirectoryPath):
        for fname in Filename:
            fobj.write(fname+"\n")
    fobj.close()        

def main():
    Border = "-"*40
    print(Border)
    print("Marvellous automation script")
    print(Border)
    if(len(sys.argv) ==2 ):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("THis automation script is used to travel the directory")

        elif(sys.argv[1]== "--u" or sys.argv[1] == "--U"):
              print("plese execute the script as")
              print("python Filename.py DirectoryName ")
              print("Directory name should be absolute path")
        else:
                DirectoryScanner(sys.argv[1])
        
    else:
        print("Invalid number of arguments")
        print("invalid usge or help")

    print(Border)
    print("Thank you for using script")
    print(Border)


if __name__ == "__main__":
    main()