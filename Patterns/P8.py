#diamond pattern star
'''
n=5
for i in range(1,n+1):
    #print spaces
    for j in range(n-i):
       print(" " , end=" ")

    #print star
    for k in range(2*i-1):
        print("*" , end=" ")
    print()

for i in range(4,0,-1):
    #print spaces
    for j in range(n-i):
       print(" " , end=" ")

    #print star
    for k in range(2*i-1):
        print("*" , end=" ")
    print()
'''


n =5
#Upper half
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(k ,end=" ")
    for k in range(i - 1, 0, -1):
        print(k ,end=" ")
    print()

#Lower half
for i in range(4,0,-1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(k ,end=" ")
    for k in range(i - 1, 0, -1):
        print(k ,end=" ")
    print()
    