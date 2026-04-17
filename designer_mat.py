N, M = input().split() # give input N as odd integer and m as three times of N
n = int(N)
m = int(M)
for i in range(1,((n+1)//2)):
    for j in range(0,(m//2)-(3*i)+2):
        print("-",end="")
    for k in range(2*i-1):
        print(".|.",end="")
    for l in range((m//2)-(3*i)+2):
        print("-",end="")
    print()                       # first half
for a in range(0,1):
    for b in range((3*n-7)//2): 
        print("-",end="")
    print("WELCOME",end="")
    for c in range((3*n-7)//2): 
        print("-",end="") 
    print()
for d in range(n//2,0,-1):
    for j in range((m//2)-(3*d)+2,0,-1):
        print("-",end="")
    print(".|."*(2*d-1),end="")
    for l in range((m//2)-(3*d)+2,0,-1):
        print("-",end="")

    print()

