#Function 
#ex
'''
def func_num(a,b):
    S=a+b
    return S
print(func_num(2,4))

def func():
    print("hello")
Out=print()#In this they print none because they have no parameter.
print(Out)

def Avg(a,d,f):
    if a!=0:
     Average = (a+d+f)/3
     return Average
    else:
     Average = (d+f)/2
     return Average
print("average is:",Avg(0,7,9))

#Default parameters
def func_num(a=3,b=7):
    S=a*b
    return S
print(func_num())

def func_num(a,b=7):
    S=a*b
    return S
print(func_num(1))

#pratice question 
#1
city = ["hari","delhi","haryana"]

game = ["hari","delhi","haryana"]

def fun_list(list):
    print(len(list))
fun_list(city)
fun_list(game)
#2

game = ["hari","delhi","haryana"]

def fun_list(list):
    print((list))
fun_list(city)

#3 
def factorial(num):
    if num == 0 or num == 1:
        return 1
    return num * factorial(num - 1)

print(factorial(4))

#4
def converter(USD):
    if USD == 0:
        return 0
    return USD * 95.31

print("INR", converter(1))

#use of end 
print("this is line 1", end=" .")
print("this is line 2")


#Recursion
def show(n):
    if(n == 0):
        return
    print(n)
    show(n - 1)
    print("END")

show(3)

def fact(n):
    if(n==0) or (n==1):
        return 1
    else:
        return n*fact(n-1)
print(fact(5))
'''
#pratice question 
def sum(n):
    if(n==0):
        return 0
    else:
        return sum+n
print(sum(12))