# initiate a class
class Employee:
    # constructor
    def __init__(self):
        print("Started executin attributes/data")
        self.id = 123
        self.salary = 50000
        self.designation = "SDE"
        print("attributes/data have been initiated ")
    
    def travel(self, destination):
        print(f"this travel method called by manually")
        print(f"Employee is now traveling to {destination}")

# creating an object
sam = Employee()

#priting the attributes 
#print(sam.salary)
#calling a method 
sam.travel("Kerala") 
print (type(sam))