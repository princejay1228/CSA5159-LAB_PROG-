def encrypt(p,k,iv):
    c=""
    prev=iv
    for i in p:
        x=ord(i)^prev
        y=x^k
        c+=chr(y)
        prev=y
    return c

def decrypt(c,k,iv):
    p=""
    prev=iv
    for i in c:
        x=ord(i)^k
        y=x^prev
        p+=chr(y)
        prev=ord(i)
    return p

def cbc():
    p=input("Enter Plain Text : ")
    k=int(input("Enter Numeric Key : "))
    iv=int(input("Enter IV : "))
    c=encrypt(p,k,iv)
    print("Cipher Text :",c)
    d=decrypt(c,k,iv)
    print("Decrypted Text :",d)

cbc()