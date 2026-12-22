class Base:
    def fun(self):
        print("Inside BASE FUN")

class Derived:
    def fun(self):
        print("Inside Derived FUN")

dobj=Derived()
dobj.fun()
