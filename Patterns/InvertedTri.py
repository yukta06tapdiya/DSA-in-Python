for i in range(0,5):
    for j in range(i,5): 
        print("*",end=" ")
    print()

n=5
for i in range(1,n+1):
    for j in range(1,n-i+2): 
        print("*",end=" ")
    print()