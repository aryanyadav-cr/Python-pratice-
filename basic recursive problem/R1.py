#Print name n time using recursion
'''
def f(i,n):
    if i>n:
        return
    print("Aryan")
    f(i+1,n)
n=3
f(1,n)

'''

#print linearly 1 to N
'''
def f(i,n):
    if i>n:
        return
    print(i)
    f(i+1,n)
n=4
f(1,n)

#print linearly N to 1
def f(i,n):
    if i<1:
        return
    print(i)
    f(i-1,n)
n=3
f(3,n)

#print numbers from 1 to N using recursion and backtracking.
def f(i,n):
    if i<1:
        return
  
    f(i-1,n)
    print(i)
n=int(input("Enter n:"))
f(3,n)


##print numbers from N to 1 using recursion and backtracking.
def f(i,n):
    if i>n:
        return
   
    f(i+1,n)
    print(i)
n=4
f(1,n)

'''
#parameterized recursion
def f(i,total):
    if i<1:
        print(total)
        return
    f(i-1, total+i)
n=3
f(n,0)

#functional recursion
def f(n):
    if n==0:
        return 0
    return n+f(n-1)
n=3
print(f(n))