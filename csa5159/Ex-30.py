def xor(a,b):
    r=""
    for i in range(len(a)):
        if a[i]==b[i]:
            r+="0"
        else:
            r+="1"
    return r

def cbcmac():
    x=input("Enter Binary Block X : ")
    t=input("Enter MAC(X) : ")
    if len(x)!=len(t):
        print("Lengths Must Be Equal")
        return
    y=xor(x,t)
    forged=x+y
    print("\nOriginal Block :",x)
    print("MAC Value      :",t)
    print("X XOR T        :",y)
    print("Forged Message :",forged)
    print("Length Of Forged Message :",len(forged))
    print("This Demonstrates CBC-MAC Extension Attack")

cbcmac()