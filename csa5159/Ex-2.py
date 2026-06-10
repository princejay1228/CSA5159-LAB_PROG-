def mono():
    p = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    k = input("Enter 26 Letter Key : ").upper()
    t = input("Enter Plain Text : ").upper()
    c = ""
    for i in t:
        if i.isalpha():
            c += k[ord(i)-65]
        else:
            c += i
    print("Cipher Text :", c)
mono()