# File Input and output in pyhton
#Read and readlines
'''
f = open("Basis/sample.txt", "r")
data = f.read()
#data = f.readline()
print(data)
f.close()

f = open("Basis/sample.txt", "w")
data = f.write("this is line i was add2")
print(data)
f.close()

f = open("Basis/sample.txt", "a")
data = f.write("\nthis is a new line")
data = f.write("\nthis is a new line3")
print(data)
f.close()

f = open("Basis/sample.txt", "r+")
print(f.read())
data=f.write("This is a new line for r+ ")
f.close()

f = open("Basis/sample.txt", "w+")
print(f.read())
data=f.write("This is a new line for w+ ")
f.close()

f = open("Basis/sample.txt", "a+")
data=f.write("\nThis is a new line for a+ ")
print(data)
f.close()
'''