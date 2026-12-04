# how to read a file in python


f = open("demo.txt", "r")
data = f.read(5)
print(data)

data2 = f.readline()

print(data2)

print(type(data))
f.close()

# how to write in a file
f = open("demo.txt", "w") 
# it is overwrite in the existing file
f.write("I start write in a file")