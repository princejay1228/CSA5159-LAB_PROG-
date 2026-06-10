def modinv(e,phi):
    for d in range(1,phi):
        if (e*d)%phi==1:
            return d

def rsa():
    e=31
    n=3599

    p=59
    q=61

    phi=(p-1)*(q-1)

    d=modinv(e,phi)

    print("p =",p)
    print("q =",q)
    print("phi =",phi)
    print("Private Key d =",d)

rsa()