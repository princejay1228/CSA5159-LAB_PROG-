def rsa_leak():
    p=int(input("Enter p : "))
    q=int(input("Enter q : "))
    e=int(input("Enter Public Key e : "))

    phi=(p-1)*(q-1)

    print("phi(n) =",phi)
    print("If d leaks, generating only new e and d is NOT safe.")
    print("A new modulus n must also be generated.")

rsa_leak()