# FN= "AisHwarya"
# LN= "R"
# Age = 30
# Loc =  "Chennai"

# print(f"My Name is {FN}, Am {Age} years old and Am from {Loc}")

# print(FN.upper())
# print(Loc.replace("Chennai", "Bangalore"))
# print (FN + " " + LN)

# print(FN.lower())

# print(FN[3])

# fruits =["apple","banana","cherry"]
# # print (fruits[1])

# fruits.append("Kiwi")
# print(fruits)

# Slicing

# numbers = [5,2,9,1,4]
# print(numbers[2:4])

# # Sorting and Reversing
# numbers.sort()
# print (numbers)

# numbers.reverse()
# print (numbers)
# squares=[x**2 for x in range(5)]
# print(squares)

# a1 =[ 1,3.5, "Happy", False,68,78,856]
# print(a1[3])
# print (len(a1))
# if len(a1)>0:
#     print ("The list is not empty")
# else:
#     print ("The list is  empty")
# print(a1[2][4])


# print(a1[1:6:2])
# print(a1[-2])
# print(a1[::-1])
# print(a1)

# Sum and Average of All Numbers in a List
# sum=0
# a1 =[ 1,3.5, "Happy", False,68,78,856]
# tot = a1[0]+a1[1]+a1[4]+a1[5]+a1[6]
# print(tot)
# Avg = (tot/5)
# print(Avg)

# alternate way

# a1 = [1,4,7,8]
# s=sum(a1)
# print (s)

# avg = s/len(a1)
# print(avg)


# Calculate the Product of All Elements

# b1 =[5,6.5,4]
# # Mul = b1[0]*b1[1]*b1[2]
# # print(Mul)

# # alternate way
# mul = 1
# for i in b1:
#     mul = mul*i   
# print (mul)

# Find Maximum and Minimum from List

# c1 =[6589,5,96,898]
# max_val = max(c1)
# print(max_val)
# min_val = min(c1)
# print(min_val)


# Exercise 6. Count Even and Odd Numbers


# d1= [6,87,65,44,88,35,78]

# eve = 0
# odd = 0
# for num in d1:
#     if num%2 ==0:
#         eve+=1
#     else:
#         odd+=1
# print("Even Number",eve)
# print("Odd Numbers",odd)


# Exercise 9. Create a Copy of a List

# d1= [6,87,65,44,88,35,78]
# copy_d1= d1.copy()
# print(d1)
# print(copy_d1)
# copy_d1.append(99)
# print(copy_d1)
# print(d1)


# Exercise 10. Combine Two Lists
# a1 =[1,2,3]
# b1=[4,5,6]
# c1= a1 + b1 
# print(c1)

# Change Element: Change the second element of a list to 200 and print the updated list.

# f1 = [3,6,8,9]
# # f1[1]=100
# # print(f1)

# Append Element: Add 600 o the end of a list and print the new list.

# f1 = [3,6,8,9]
# f1.append(10)
# print(f1)

# Insert Element: Insert 300 at the third position (index 2) of a list and print the result.

# f1 = [3,6,8,9]
# f1.insert(2,300)
# print(f1)

# Remove Element (by value): Remove 600 from the list and print the list.

# f1 = [5,600,6,8]
# f1.remove(600)
# print(f1)f1 = [5,600,6,8]

# alternate way using for loop

# for num in f1:
#     if num == 600:
#         f1.remove(num)
# print(f1)

# alternate way

# f1 = [num for num in f1 if num!=600]
# # print(f1)
 
# Remove Element (by index): Remove the element at index 2 from the list print the list.

# f1 = [5,600,6,8]
# print (f1)
# remove =f1.pop(2)
# print (f1)
