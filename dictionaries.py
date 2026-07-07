# a1 = {
#         "fname":"Aish",
#         "lname":"R",
#         "age" : 23
# }

# print (a1)
# print(a1["lname"])
# a1["location"] ="Chennai"
# print(a1)
# del a1["age"]
# print(a1)

# Exercise 3: Dictionary from Two Lists

# names= ["Alice", "Bob","Charlie"]
# ages = [56,78,90]
# a1= {name:age for name,age in zip(names,ages)}
# print(a1)

# Exercise 4: Clear Dictionary

# a1 = {"name" : "Aish", "age" : 35}
# a1.clear()
# print(a1)

# # # Exercise 5: Merge Dictionaries
# a1 = {"name" : "Aish", "age" : 35}
# a2 = {"name1" : "Ram", "age1" : 45}
# a3 = {**a1,**a2}
# print (a3)

# Exercise 6: Access Nested Dictionary

# student = {"name" : "Dave", "grades" : {"mat": 88, "Sci": 67,"Tam":90}}
# print(student["grades"]["Sci"])

# Exercise 7: Access ‘history’ Key From a Nested Dictionary

# student = {"name" : "Dave", "grades" : {"mat": 88, "his": 67,"Tam":90}}
# print(student["grades"]["his"])

# Exercise 8: Initialize Dictionary with Default Values

# Keys = ["apple","banana","Guava"]
# a1= dict.fromkeys(Keys,0)
# print(a1)

# Exercise 9: Rename a Key of Dictionary

# student = {"name" : "Dave", "grades" : {"mat": 88, "his": 67,"Tam":90}}
# student["marks"] = student.pop("grades")
# print(student)


# Exercise 10: Delete a List of Keys
# a1 = {"name" : "Aish", "age" : 35}
# del a1["age"]
# print (a1)

