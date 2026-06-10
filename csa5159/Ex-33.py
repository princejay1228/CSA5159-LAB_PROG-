def encrypt(txt,key):
    c=""
    for i in txt:
        x=ord(i)
        y=x^key
        c+=chr(y)
    return c

def decrypt(txt,key):
    p=""
    for i in txt:
        x=ord(i)
        y=x^key
        p+=chr(y)
    return p

def sdes():
    p=input("Enter Plain Text : ")
    k=int(input("Enter Numeric Key : "))
    print("\nEncryption Process")
    for i in p:
        print(i,"->",ord(i)^k)
    c=encrypt(p,k)
    print("\nCipher Text :",c)
    d=decrypt(c,k)
    print("Decrypted Text :",d)
    if d==p:
        print("Successful Decryption")
    else:
        print("Decryption Failed")

sdes()