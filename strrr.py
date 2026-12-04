#   string function in python
# concatenate and len function


str1= "Hello guys\n"
str2 = "lets make fun"
print(str1+str2)
print(len(str1))

# indexing in python

ch = str1[4]
# accesing charracter at the position
print(ch)

# slicing in python

ch1 = "BE CRAZY"
print(ch1[1:4]) 

# string another function

print(ch1.endswith("zy"))

# capitalize

print(str2.capitalize())

# replace

print(ch1.replace("BE", "She"))

# find return that index

print(str2.find("make"))

# count used to find occurance of substring

print(str1.count("l"))

# conditional statement 

light ="green"

if(light=="red"):
  print("stop")
elif(light =="yellow"):
  print("wait")
elif(light == "green"):
  print("go")
else:
   print("light is not working")