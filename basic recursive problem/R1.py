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



#reverse a array using recursion with two variable

def reverse(arr,l,r):
    if l>=r:
       return
    arr[l],arr[r]=arr[r],arr[l]
    reverse(arr,l+1,r-1)
arr=[1,2,3,4,5]
reverse(arr,0,len(arr)-1)
print(arr)


#reverse a array using recursion with one variable
def f(arr,i):
    n=len(arr)
    if i>=n//2:
        return
    arr[i],arr[n-i-1]=arr[n-i-1],arr[i]
    f(arr,i+1)

arr=[1,3,5,7,9]
f(arr,0)
print(arr)
'''
#Check the string are palindrome 

def f(s,i):
   n=len(s)

   if i>=n//2:
       return True
   
   if s[i]!=s[n-i-1]:
        return False
   return f(s,i+1)

s="hello"
if f(s,0):
    print("palindrome")
else:
    print("not palindrom")
   
def f(s,i):
   n=len(s)

   if i>=n//2:
       return True
   
   if s[i]!=s[n-i-1]:
        return False
   return f(s,i+1)

s="121"
if f(s,0):
    print("palindrome")
else:
    print("not palindrom")
   