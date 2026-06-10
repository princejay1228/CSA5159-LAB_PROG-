def mono_attack():
    c=input("Enter Cipher Text : ").upper()
    freq={}
    for i in c:
        if i.isalpha():
            freq[i]=freq.get(i,0)+1
    order=sorted(freq.items(),key=lambda x:x[1],reverse=True)
    english="ETAOINSHRDLCUMWFGYPBVKJXQZ"
    mapping={}
    print("\nFrequency Analysis")
    for i,j in order:
        print(i,":",j)
    for i in range(min(len(order),26)):
        mapping[order[i][0]]=english[i]
    print("\nGenerated Mapping")
    for i in mapping:
        print(i,"->",mapping[i])
    result=""
    for i in c:
        if i in mapping:
            result+=mapping[i]
        else:
            result+=i
    print("\nMost Likely Plaintext")
    print(result)

mono_attack()