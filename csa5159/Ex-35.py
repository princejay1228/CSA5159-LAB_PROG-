def otp():
    p=input("Enter Plain Text : ").upper()
    p=p.replace(" ","")
    k=list(map(int,input("Enter Key Stream : ").split()))
    if len(k)<len(p):
        print("Key Stream Too Short")
        return
    c=""
    print("\nEncryption Steps")
    for i in range(len(p)):
        x=ord(p[i])-65
        y=(x+k[i])%26
        z=chr(y+65)
        c+=z
        print(p[i],"(",x,") +",k[i],"=",z)
    print("\nCipher Text :",c)
    d=""
    print("\nDecryption Steps")
    for i in range(len(c)):
        x=ord(c[i])-65
        y=(x-k[i])%26
        z=chr(y+65)
        d+=z
        print(c[i],"(",x,") -",k[i],"=",z)
    print("\nDecrypted Text :",d)

otp()