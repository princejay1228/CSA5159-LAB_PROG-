def playfair_matrix():
    k=input("Enter Keyword : ").upper()
    k=k.replace("J","I")
    s=""
    for i in k+"ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if i not in s:
            s+=i
    print("\nPlayfair Matrix")
    for i in range(0,25,5):
        print(*s[i:i+5])
playfair_matrix()