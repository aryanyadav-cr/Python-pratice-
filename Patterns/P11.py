#hollow right traingle
'''
n=5
for i in range(n):
    for j in range(i+1):
        if i==n-1 or j==0 or j==i:
            print("*" , end=" ")
        else: 
            print(" ", end=" ")
    print()
'''

##Inverted traingle
'''
n=5
for i in range(n,0,-1):
    for j in range(i+1):
        if i==n or j==0 or j==i:
            print("*" , end=" ")
        else: 
            print(" ", end=" ")
    print()

'''

#hollow triangle 
'''
n = 5

for i in range(n):
    for j in range(n - i - 1):
        print(" ", end=" ")

    for k in range(2 * i + 1):
        if i == n - 1 or k == 0 or k == 2 * i:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()
'''
#inverted
'''
n=5
for i in range(n):
    for j in range(i):
        print(" ",end=" ")

    for k in range(2*(n-i)-1):
        if i==0 or k==0 or k==2*(n-i)-2:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()






    
#lower

'''

#Diamond 

n=5
#upper 
for i in range(n):
    for j in range(n-i-1):
        print(" ", end=" ")
    for k in range(2*i+1):
        if  k==0 or k==2*i:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

#lower
for i in range(1,n):
    for j in range(i):
        print(" ", end=" ")
    for k in range(2*(n-i)-1):
        if  k==0 or k==2*(n-i)-2:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
