def diffie():
    q=int(input("Enter q : "))
    a=int(input("Enter a : "))

    xa=int(input("Alice Secret : "))
    xb=int(input("Bob Secret : "))

    ya=xa**a
    yb=xb**a

    print("Alice Sends :",ya)
    print("Bob Sends :",yb)

    ka=yb**xa
    kb=ya**xb

    print("Alice Key :",ka)
    print("Bob Key :",kb)

diffie()