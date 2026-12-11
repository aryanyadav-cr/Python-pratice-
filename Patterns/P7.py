#Pyramid pattern

# n=5
# for i in range(1,n+1):
#     #print spaces
#     for j in range(n-i):
#        print(" " , end=" ")

#     #print star
#     for k in range(2*i-1):
#         print("*" , end=" ")
#     print()

# n=4
# for i in range(1,n+1):
#     #print spaces
#     for j in range(n-i):
#        print(" " , end=" ")

#     #print star
#     for k in range(2*i-1):
#         print("*" , end=" ")
#     print()

# Inverted Pyramid/

n=5
for i in range(5,0,-1):
    #print spaces
    for j in range(n-i):
       print(" " , end=" ")

    #print star
    for k in range(2*i-1):
        print("*" , end=" ")
    print()