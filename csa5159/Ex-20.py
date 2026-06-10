def ecb():
    p=input("Enter Plain Text : ")
    c=""
    for i in p:
        c+=chr(ord(i)+1)
    print("Cipher Text :",c)

ecb()