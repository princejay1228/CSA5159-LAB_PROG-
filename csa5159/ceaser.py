def ceaser():
    a=input("enter the the plain text:")
    b=''
    for i in a:
        if i.isalpha():
            if i.islower():
                b+=chr((ord(i)+3)%26+97)
            elif i.isupper():
                b+=chr((ord(i)+3)%26+65)

        else:
            b+= i
    print("cyphered text:",b)
ceaser()
            
def affine():
    a=input("enter the the plain text:")
    c=int(input("enter the key:"))
    b=''
    for i in a:
        if i.isalpha():
            if i.islower():
                b+=chr((ord(i)+c)%26+97)
            elif i.isupper():
                b+=chr((ord(i)+c)%26+65)

        else:
            b+= i
    print("cyphered text:",b)
affine()
def monoalpha():
    a=input("enter the the plain text:")
    b=list('abcdefghijklmnopqrstuvwxyz')
    c=list('zxcvbnmasdfghjklpoiuytrewq')
    d=''
    for i in a:
        if i.isalpha():
                d+=c[b.index(i)]
        else:
            b+= i
    print("cyphered text:",d)
monoalpha()
