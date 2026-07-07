class cat:
    def speak (self):
        print ("meow")
class dog:
    def speak (self):
        print("woof")

animal = [cat(),dog()]

for i in animal :
    i.speak()


