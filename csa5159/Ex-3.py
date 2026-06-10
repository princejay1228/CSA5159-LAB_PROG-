def playfair():
    k = input("Enter Keyword : ").upper().replace("J","I")
    s = ""
    for i in k + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if i not in s:
            s += i
    print("\nPlayfair Matrix:\n")
    for i in range(0,25,5):
        print(*s[i:i+5])
playfair()