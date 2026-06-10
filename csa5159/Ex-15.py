def attack():
    c=input("Enter Cipher Text : ").upper()
    n=int(input("How Many Possibilities : "))
    for k in range(n):
        p=""
        for i in c:
            if i.isalpha():
                p+=chr((ord(i)-65-k)%26+65)
            else:
                p+=i
        print("Key",k,":",p)

attack()