import random

def dsa():
    msg=input("Enter Message : ")
    k1=random.randint(1,1000)
    k2=random.randint(1,1000)
    h=abs(hash(msg))%100000
    s1=h+k1
    s2=h+k2
    print("\nMessage Hash :",h)
    print("Random k1 :",k1)
    print("Random k2 :",k2)
    print("Signature 1 :",s1)
    print("Signature 2 :",s2)
    if s1!=s2:
        print("Different Signatures Generated")
        print("DSA Uses Random k For Every Signature")
    else:
        print("Same Signature Generated")

dsa()