import threading

def display():
    print("Inside display:",threading.get_ident())

def main():
    print("Inside mai:",threading.get_ident())

    display()

if __name__ == "__main__":
    main()