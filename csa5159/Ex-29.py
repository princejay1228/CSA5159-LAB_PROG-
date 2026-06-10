def sha3():
    rows=int(input("Enter Number Of Rows : "))
    cols=int(input("Enter Number Of Columns : "))
    state=[]
    nz=0
    z=0
    print("Enter Matrix Values :")
    for i in range(rows):
        row=[]
        for j in range(cols):
            bit=int(input(f"Lane[{i}][{j}] : "))
            row.append(bit)
        state.append(row)
    print("\nState Matrix")
    for i in range(rows):
        for j in range(cols):
            print(state[i][j],end=" ")
            if state[i][j]==0:
                z+=1
            else:
                nz+=1
        print()
    print("\nNon Zero Lanes :",nz)
    print("Zero Lanes :",z)
    total=rows*cols
    print("Total Lanes :",total)
    if z==0:
        print("All Lanes Are Active")
    else:
        print("Some Lanes Are Still Zero")
        print("Percentage Active :",round((nz/total)*100,2),"%")

sha3()