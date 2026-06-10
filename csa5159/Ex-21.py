def padding():
    msg=input("Enter Message : ")
    block=int(input("Enter Block Size : "))
    b=""
    for i in msg:
        b+=format(ord(i),'08b')
    b+='1'
    while len(b)%block!=0:
        b+='0'
    print("Padded Binary Data :")
    print(b)
    print("Total Bits :",len(b))

padding()