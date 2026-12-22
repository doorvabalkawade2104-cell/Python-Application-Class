class Demo:
        #class Variable
        Value1=10
        Value2=20

        def __init__(self):
                self.No1 =11
                self.No2 =21

        #instance method
        def fun(self):
                print("Inside instance method named as fun")
                print(self.No1)
                print(self.No2)
        #         print(Demo.Value1)              #NameError: name 'self' is not defined
        #         print(Demo.Value2)              AttributeError: type object 'Demo' has no attribute 'No1'
        @classmethod 
        def gun(cls):
                print("Inside instance method named as gun")
                print(Demo.No1)
                print(Demo.No2)
                print(Demo.Value1)
                print(Demo.Value2)

#obejct creation
dobj=Demo.gun()
Demo.gun               