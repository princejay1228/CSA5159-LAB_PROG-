def freq():
    c=input("Enter Cipher Text : ").upper()
    d={}
    for i in c:
        if i.isalpha():
            d[i]=d.get(i,0)+1
    for i,j in sorted(d.items(),key=lambda x:x[1],reverse=True):
        print(i,":",j)

freq()