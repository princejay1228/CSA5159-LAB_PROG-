def cbc():
    p=input("Enter Plain Text : ")
    iv=input("Enter IV : ")
    c=""
    prev=iv
    for i in p:
        x=ord(i)^ord(prev[0])
        c+=chr(x)
        prev=chr(x)
    print("Cipher Text :",c)

cbc()