def otp():
    p=input("Enter Plain Text : ").upper()
    p=p.replace(" ","")
    k=list(map(int,input("Enter Key Stream : ").split()))
    c=""
    for i in range(len(p)):
        x=ord(p[i])-65
        y=(x+k[i])%26
        c+=chr(y+65)
    print("Cipher Text :",c)

otp()