def mono_attack():
    c=input("Enter Cipher Text : ").upper()
    freq={}
    for i in c:
        if i.isalpha():
            freq[i]=freq.get(i,0)+1
    order=sorted(freq.items(),key=lambda x:x[1],reverse=True)
    print("\nLetter Frequencies")
    for i,j in order:
        print(i,":",j)
    english="ETAOINSHRDLCUMWFGYPBVKJXQZ"
    print("\nSuggested Mapping")
    for i in range(min(len(order),26)):
        print(order[i][0],"->",english[i])
    guess=""
    mapping={}
    for i in range(min(len(order),26)):
        mapping[order[i][0]]=english[i]
    for i in c:
        if i in mapping:
            guess+=mapping[i]
        else:
            guess+=i
    print("\nPossible Plaintext")
    print(guess)

mono_attack()