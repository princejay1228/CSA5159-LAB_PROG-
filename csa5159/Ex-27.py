def power(a,b,n):
    r=1
    while b>0:
        r=(r*a)%n
        b-=1
    return r

def rsa_char():
    msg=input("Enter Message : ").upper()
    e=int(input("Enter e : "))
    n=int(input("Enter n : "))

    print("Cipher Blocks :")

    for i in msg:
        if i.isalpha():
            m=ord(i)-65
            c=power(m,e,n)
            print(c,end=" ")

rsa_char()