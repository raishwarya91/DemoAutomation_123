# a= lambda x,y,z : print(x*y*z) 
# a(3,5,4)

# a= lambda x,y,z : print(x+y+z) 
# a(3.5,5,4)


# a= lambda x,y : print(x-y) 
# a(5,4)

# a(input("Enter the values for x"))
# a(input("Enter the values for y"))
# a(input("Enter the values for z"))

# Write a Python program to square and cube every number in a given list of integers using Lambda

# list_1= [4,6,8,9]
# Square_Root=list(map(lambda x:x**2,list_1))
# print(Square_Root)

# Cube_root=list(map(lambda x:x**3,list_1))
# print(Cube_root)

# Write a Python program to count the even and odd numbers in a given list of integers using Lambda.
# list_1= [4,5,8,9]
# even_num = list(filter(lambda x:x%2==0,list_1))
# print (even_num)
# odd_num = list(filter(lambda x:x%2!=0,list_1))
# print (odd_num)


# Write a Python program to add two given lists using map and lambda.

# list_1 = [4,5,6,7]
# list_2 = [6,7,8,0]

# add = list(map(lambda x,y : x+y, list_1, list_2))
# print(add)

# Write a Python program to sort tuples using Lambda.

# tuples = (8, 34, 67, 45)
# list_1 = list(tuples)
# x = sorted (list_1,key=lambda y:y)
# print(x)

# import functools
# from functools import reduce
# numbers = [1,2,3,4]
# product = reduce(lambda x,y : x*y,numbers)
# print(product)
