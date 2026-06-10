def freq():
    c=input("Enter Cipher Text : ")
    d={}
    for i in c:
        if i.isalpha():
            i=i.upper()
            if i in d:
                d[i]+=1
            else:
                d[i]=1
    print("\nFrequency Table")
    for i,j in sorted(d.items(),key=lambda x:x[1],reverse=True):
        print(i,":",j)
freq()