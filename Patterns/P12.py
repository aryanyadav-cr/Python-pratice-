#butterfly pattern
'''
n=5
#upper half
for i in range(1,n+1):
    for j in range(i):
        print("*" , end=" ")

    for j in range(2*(n-i)):
        print(" " , end=" ")

    for j in range(i):
        print("*" , end=" ")
    print()


#lower half
for i in range(n,0,-1):
    for j in range(i):
        print("*" , end=" ")

    for j in range(2*(n-i)):
        print(" " , end=" ")

    for j in range(i):
        print("*" , end=" ")
    print()
'''
#Hourglass pattern
'''
n=5
#upper
for i in range(n,0,-1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print("*",end=" ")
    print()
#lower
for i in range(2,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print("*",end=" ")
    print()
'''

#X pattern
'''
n=4


#lower
for i in range(n):
    for j in range(i):
        print(" ", end=" ")
    for k in range(2*(n-i)-1):
        if  k==0 or k==2*(n-i)-2:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
for i in range(1,n):
    for j in range(n-i-1):
        print(" ", end=" ")
    for k in range(2*i+1):
        if  k==0 or k==2*i:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
'''


#plus pattern
for i in range(5):
    if i == 2:
        print("*" * 7)
    else:
        print(" " * 3 + "*")


#Sandglass number pattern
'''
n=5

for i in range(n,0,-1):
    for j in range(n-i):
        print(" ", end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    print()

for i in range(2,n+1):
    for j in range(n-i):
        print(" ", end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    print()
'''
'''
#pascals triangl 
n = 5

for i in range(n):
    num = 1

    # spaces
    for j in range(n-i-1):
        print(" ", end=" ")

    # numbers
    for j in range(i+1):
        print(num, end="   ")
        num = num * (i-j) // (j+1)

    print()
'''


#multiplication table pattern
'''
n=5
for i in range(1,n+1):
    for j in range(1,n+1):
        j=j*i
        print(j, end=" ")
       
    print()
'''
