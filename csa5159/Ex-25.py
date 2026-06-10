def gcd(a,b):
    while b:
        a,b=b,a%b
    return a

def rsa_attack():
    n=int(input("Enter n : "))
    m=int(input("Enter Plaintext Block : "))

    g=gcd(n,m)

    if g>1:
        print("Common Factor Found :",g)
        print("Other Factor :",n//g)
        print("RSA Can Be Broken")
    else:
        print("No Common Factor Found")

rsa_attack()