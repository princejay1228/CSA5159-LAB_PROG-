def padding():
    msg=input("Enter Message : ")
    block=int(input("Enter Block Size : "))
    b=""
    for i in msg:
        b+=format(ord(i),"08b")
    print("\nOriginal Binary :")
    print(b)
    print("Original Length :",len(b))
    b+="1"
    while len(b)%block!=0:
        b+="0"
    print("\nPadded Binary :")
    print(b)
    print("Padded Length :",len(b))
    print("Number Of Padding Bits :",len(b)-(len(msg)*8))

padding()