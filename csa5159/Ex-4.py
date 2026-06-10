def vigenere():
    p = input("Enter Plain Text : ").upper()
    k = input("Enter Key : ").upper()
    c = ""
    j = 0
    for i in p:
        if i.isalpha():
            s = ord(k[j % len(k)]) - 65
            c += chr((ord(i)-65+s)%26+65)
            j += 1
        else:
            c += i
    print("Cipher Text :", c)
vigenere()