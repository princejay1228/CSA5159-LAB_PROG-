def des_keys():
    k=[]
    n=int(input("Enter Number Of Round Keys : "))
    for i in range(n):
        k.append(input("Enter Key : "))
    print("Decryption Order :")
    for i in k[::-1]:
        print(i)

des_keys()