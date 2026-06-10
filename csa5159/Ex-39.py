def additive_attack():
    c=input("Enter Cipher Text : ").upper()
    top=int(input("How Many Keys To Try : "))
    if top>26:
        top=26
    for k in range(top):
        p=""
        for i in c:
            if i.isalpha():
                p+=chr((ord(i)-65-k)%26+65)
            else:
                p+=i
        print("\nKey =",k)
        print("Plaintext :",p)

additive_attack()