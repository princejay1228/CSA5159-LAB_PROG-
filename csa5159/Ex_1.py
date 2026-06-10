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