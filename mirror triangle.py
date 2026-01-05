rows=int(input("Enter the number of rows: "))
f=1
for i in range(1, rows+1):
    print("* "*f)
    f+=1
print("-"*(rows*2))
for i in range(1,rows+ 1):
    print("* "*(f-1))
    f-=1

