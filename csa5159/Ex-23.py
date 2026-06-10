def ctr():
    p=input("Enter Plain Text : ")
    k=int(input("Enter Key : "))
    ctr=int(input("Enter Starting Counter : "))
    c=""
    temp=ctr

    for i in p:
        ks=(temp^k)%256
        c+=chr(ord(i)^ks)
        temp+=1

    print("Cipher Text :",c)

    d=""
    temp=ctr

    for i in c:
        ks=(temp^k)%256
        d+=chr(ord(i)^ks)
        temp+=1

    print("Decrypted Text :",d)

ctr()