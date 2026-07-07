# class A :
#     a=20
#     def add1 (self):
#         print("first number")
# class B(A) :
#     b=30
#     def add2 (self):
#         print("second number")
# class C(B):

#     def add3(self):
#         self.c= self.a +self.b
#         print(self.c)
# obj = C()
# obj.add3()
# obj.add1()
# obj.add2()
# print(obj.a)
# print(obj.b)
# print(obj.c)

# Overridding Concept

# class A :
#     a=20
#     def add1 (self):
#         print("first number")
# class B(A) :
#     b=30
#     def add1 (self):
#         print("second number")
# class C(B):

#     def add1(self):
#         self.c= self.a +self.b
#         print(self.c)
# obj = C()

# obj.add1()

# print(obj.a)
# print(obj.b)
# print(obj.c)



class A :
    a=20
    def add1 (self):
        print("first number")
class B(A) :
    b=30
    def add1 (self):
        print("second number")
class C(B):

    def add1(self):
        self.c= self.a +self.b
        print(self.c)
    
obj = C()

obj.add1()
print(obj.a)
print(obj.b)
print(obj.c)






