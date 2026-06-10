def affine_attack():
    c=input("Enter Cipher Text : ").upper()
    f={}
    for i in c:
        if i.isalpha():
            if i in f:
                f[i]+=1
            else:
                f[i]=1
    s=sorted(f.items(),key=lambda x:x[1],reverse=True)
    print("\nLetter Frequencies")
    for i,j in s:
        print(i,":",j)
affine_attack()