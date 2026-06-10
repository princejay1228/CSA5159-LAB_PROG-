def keyword_cipher():
    k=input("Enter Keyword : ").upper()
    s=""
    for i in k:
        if i not in s:
            s+=i
    for i in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        if i not in s:
            s+=i
    print("Cipher Alphabet :",s)
    t=input("Enter Plain Text : ").upper()
    c=""
    for i in t:
        if i.isalpha():
            c+=s[ord(i)-65]
        else:
            c+=i
    print("Cipher Text :",c)
keyword_cipher()