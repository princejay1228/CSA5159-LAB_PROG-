def affine():
    p=input("Enter Plain Text : ").upper()
    a=int(input("Enter a : "))
    b=int(input("Enter b : "))
    c=""
    for i in p:
        if i.isalpha():
            x=ord(i)-65
            y=(a*x+b)%26
            c+=chr(y+65)
        else:
            c+=i
    print("Cipher Text :",c)
affine()