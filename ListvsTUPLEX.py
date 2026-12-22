#                LIST             TUPLE
#indexed        YES             YES
#ordered        YES             YES
#mutable        YES             NO
#heterogeneous  YES             YES
def main():
   Data1 = [10,3.14,"pune",True] #list
   Data2 = (10,3.14,True,"Pune") #tuple

   print(Data1)
   print(Data2)

   print(Data1[0])
   print(Data2[0])

if __name__ == "__main__":
    main()