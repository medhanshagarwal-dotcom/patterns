n=int(input("Enter the number of Rows: "))

if n%2==0:
    halfdia=n//2
else:
    halfdia=(n+1)//2
space=halfdia-1

for i in range(1, halfdia+1):
    for j in range(1, space+1):
        print(end=' ')
    space-=1
    num=1
    for j in range(2*i-1):
        print(end=str(num))
        num+=1
    print()
space=1
for i in range(1, halfdia):
    for j in range(1, space+1):
        print(end=' ')
    space+=1
    num=1
    for j in range(1, 2*(halfdia-i)):
        print(end=str(num))
        num+=1
    print()

