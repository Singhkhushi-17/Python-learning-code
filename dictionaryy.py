
info = {
    "name" :"khushi",
    "cgpa" : 9.0,
    "formula": "pie",
    "subject" : ["C","C++", "Python"],
    "topics":("set","tupple"),

    "age" : 23,
    "Is_true" : "true"
}
print(info)
print(info["topics"])
print(info["subject"])

info["name"] = "Ananya"
info["surname"] = "dubbey"
print(info)
print(info.keys())

student = {
    "name": "Happy",
    "age":23,
    # nested dictionary
    "subject":{
        "phy":23,
        "maths":80,
        "chemistry":40

    }
}
print(student)
print(student["subject"]["maths"])
# typecasting in list values 
print(list(student.keys()))
print(student.values())
# items return key value pair as tupple 
print(student.items())

# how to access key value
print(student["name"])
print(student.get("name"))

# how to update data in python
student.update({"city":"banglore"})
print(student)