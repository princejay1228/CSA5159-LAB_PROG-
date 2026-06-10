def hill():
    p=input("Enter Plain Text : ").upper()
    p=p.replace(" ","")
    if len(p)%2!=0:
        p+='X'
    k=[[9,4],[5,7]]
    c=""
    for i in range(0,len(p),2):
        a=ord(p[i])-65
        b=ord(p[i+1])-65
        x=(9*a+4*b)%26
        y=(5*a+7*b)%26
        c+=chr(x+65)
        c+=chr(y+65)
    print("Cipher Text :",c)

hill()