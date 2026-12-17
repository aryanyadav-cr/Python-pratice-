#hollow number pyramid
'''
n = 5

for i in range(1, n+1):
    for j in range(n-i):
        print(" ", end=" ")

    for j in range(1, i+1):
        if j == 1 or i == n:
            print(j, end=" ")
        else:
            print(" ", end=" ")

    for j in range(i-1, 0, -1):
        if j == 1 or i == n:
            print(j, end=" ")
        else:
            print(" ", end=" ")

    print()

#Alphabet Triangle.
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(chr(64+j),end=" ")
    print()

#invert
n=5
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(chr(64+j),end=" ")
    print()

#Repeated Alphabet Triangle.
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(chr(64+i),end=" ")
    print()

#Alphabet Inverted Repeated Triangle
n=5
for i in range(n,0,-1):
    for j in range(i):
        print(chr(64+i),end=" ")
    print()
'''
#Continuous Alphabet Triangle
'''
n=5
num=64
for i in range(1,n+1):
    for j in range(i):
        num += 1
        print(chr(num),end=" ")
    print()

#Continuous Alphabet Inverted Triangle


n=5
num=64
for i in range(n,0,-1):
    for j in range(i):
        num +=1
        print(chr(num),end=" ")
    print()
    '''
#Alphabet Pyramid
n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i):
        print(chr(65+k),end=" ")
    print()