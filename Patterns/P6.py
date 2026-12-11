#Right-aligned triangle

# n=5
# for i in range(1,n+1):
#     #print spaces
#     for j in range(n-i):
#        print(" " , end=" ")

#     #print star
#     for k in range(i):
#         print("*" , end=" ")
#     print()

# In negative

n=5
for i in range(5,0,-1):
    #print spaces
    for j in range(n-i):
       print(" " , end=" ")

    #print star
    for k in range(i):
        print("*" , end=" ")
    print()