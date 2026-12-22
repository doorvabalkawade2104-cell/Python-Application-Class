import threading

def display(No ):   #def Display(*No)

    print(f"Inside display {No}:",threading.get_ident())

def main():
    print("Inside main:",threading.get_ident())


    tobj = threading.Thread(target=display,args=(11,))
    tobj.start()

if __name__ == "__main__":
    main()