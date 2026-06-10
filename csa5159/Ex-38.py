def hill_attack():
    p=input("Enter Plaintext Pair : ").upper()
    c=input("Enter Ciphertext Pair : ").upper()
    if len(p)!=2 or len(c)!=2:
        print("Enter Exactly 2 Letters")
        return
    p1=ord(p[0])-65
    p2=ord(p[1])-65
    c1=ord(c[0])-65
    c2=ord(c[1])-65
    print("\nPlaintext Vector")
    print("[",p1,",",p2,"]")
    print("\nCiphertext Vector")
    print("[",c1,",",c2,"]")
    print("\nEquations")
    print("c1=(k11*",p1,"+ k12*",p2,") mod 26")
    print("c2=(k21*",p1,"+ k22*",p2,") mod 26")
    print("\nCollect More Plaintext-Ciphertext Pairs")
    print("Solve Simultaneous Equations")
    print("Recover Hill Cipher Key Matrix")

hill_attack()