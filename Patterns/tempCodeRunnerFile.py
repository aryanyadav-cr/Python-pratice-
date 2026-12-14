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

'''

#Alternating Star and Number Pattern

n=5
for i in range(n):
    for j in range(1,n):
        if i%2==0:
            print("*",end=" ")
        else:
            print(i,end=" ")
    print()