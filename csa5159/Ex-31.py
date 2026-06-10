def leftshift(b):
    return b[1:]+"0"

def cmac():
    k=input("Enter Binary Key : ")
    if len(k)==0:
        print("Invalid Key")
        return
    print("\nOriginal Key :",k)
    k1=leftshift(k)
    if k[0]=="1":
        temp=list(k1)
        temp[-1]="1"
        k1="".join(temp)
    print("Subkey K1 :",k1)
    k2=leftshift(k1)
    if k1[0]=="1":
        temp=list(k2)
        temp[-1]="1"
        k2="".join(temp)
    print("Subkey K2 :",k2)
    print("\nSummary")
    print("Original Length :",len(k))
    print("K1 Length :",len(k1))
    print("K2 Length :",len(k2))

cmac()