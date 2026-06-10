def find(ch,m):
    for i in range(5):
        for j in range(5):
            if m[i][j]==ch:
                return i,j

def playfair():
    m=[['M','F','H','I','K'],
       ['U','N','O','P','Q'],
       ['Z','V','W','X','Y'],
       ['E','L','A','R','G'],
       ['D','S','T','B','C']]
    t=input("Enter Message : ").upper()
    t=t.replace("J","I")
    t="".join(t.split())
    p=[]
    i=0
    while i<len(t):
        if i==len(t)-1:
            p.append(t[i]+'X')
            i+=1
        elif t[i]==t[i+1]:
            p.append(t[i]+'X')
            i+=1
        else:
            p.append(t[i]+t[i+1])
            i+=2
    c=""
    for x in p:
        r1,c1=find(x[0],m)
        r2,c2=find(x[1],m)
        if r1==r2:
            c+=m[r1][(c1+1)%5]
            c+=m[r2][(c2+1)%5]
        elif c1==c2:
            c+=m[(r1+1)%5][c1]
            c+=m[(r2+1)%5][c2]
        else:
            c+=m[r1][c2]
            c+=m[r2][c1]
    print("Cipher Text :",c)

playfair()