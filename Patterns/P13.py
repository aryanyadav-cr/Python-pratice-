#Concentric Square number pattern
'''
n=4
size = 2*n-1
for i in range(size):
    for j in range(size):
        top = i
        left = j
        bottom=size-1-i
        right = size-1-j
        Value = n-min(top,left,bottom,right)
        print(Value,end=" ")
    print()



#Alternating Star and Number Pattern

n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        if i%2==0:
            print("*",end=" ")
        else:
            print(j,end=" ")
    print()
'''



#Number Zigzag Pattern
'''
n=5
num=1
for i in range(1,n+1):
    for j in range(1,i+1):
        
        print(num,end=" ")
        num = 1+num
    print()
'''

#Zigzag Pattern
'''
n=3
m=9
for i in range(n):
    for j in range(m):
        if(i+j)%4==0 or (i%2==1 and j%4==0):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
#Consecutive Number Square Pattern
'''
n=5
num=1
for i in range(1,n+1):
    for j in range(1,n+1):
        
        print(num,end=" ")
        num = 1+num
    print()
'''
#Binary Triangle Pattern
'''

n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        if (i+j)%2==0:
            print("1",end=" ")
        else:
            print("0",end=" ")
    print()
'''
#Alternating 0 and 1 Square Pattern
'''
n=5
for i in range(1,n+1):
    for j in range(1,n+1):
        if (i+j)%2==0:
            print("1",end=" ")
        else:
            print("0",end=" ")
    print()
'''
#Number Pyramid
n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    for k in range(i-1,0,-1):
        print(k,end=" ")
    print()