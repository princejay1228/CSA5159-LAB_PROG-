def affine():
    p=input("Enter Plain Text : ").upper()
    a=int(input("Enter a : "))
    b=int(input("Enter b : "))
    if a%2==0 or a==13:
        print("Invalid a Value")
        return
    c=""
    print("\nEncryption Steps")
    for i in p:
        if i.isalpha():
            x=ord(i)-65
            y=(a*x+b)%26
            z=chr(y+65)
            c+=z
            print(i,"->",x,"->",y,"->",z)
        else:
            c+=i
    print("\nCipher Text :",c)

affine()