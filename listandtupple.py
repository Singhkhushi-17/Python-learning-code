
marks = [23,44,56,56,78,89,90,100]
print(marks)
print(type(marks))
print(marks[4])
print(len(marks))
# similar to string 

student =["khushi", 23, 5.0]
print(student)

# list are mutable in python
student[0] = "Krishy"
print(student)

# appent method in list 
num = [3,6,9,0]
num.append(89)
print(num)
# sorting method in ascending order
num.sort()
print(num)

# sort method also applicable in string values 
str = ["cool","attitude", "perfect"]
str.sort()
print(str)

# reverse method in list in python

marks.reverse()
print(marks)

# insert method in python
student.insert(1,"ananya")
print(student)


# TUPPLE IN PYTHON
tup =(23,45,67,89)
# tup[2] =4
# not allowed in tuple in python to modify the data
print(type(tup))
print("values of tupple in python is:", tup)
# can be accesible
print(tup[2])


tup2 =()
print(tup2)
tup3 =(1,)

print(tup3)


# practice question wap to store 3 favourite movies and store them in list

list = str(input("enter your three favourite movie:"))