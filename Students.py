class CSStudent:

    # Class Variable
    stream = 'cse'

    # The innit method or constructor
    def __init__(self, roll):

        # Instance Variable
        self.roll = roll

    def setAddress(self, address):
        self.address = address

    # Retrieves instance variable
    def getAddress(self):
        return self.address

# Driver code
add = CSStudent(101)
add.setAddress("Oregon, USA")
print(add.getAddress())

# Obj of CSStudent class
a = CSStudent(101)
b = CSStudent(102)

print(a.stream) #Prints "cse"
print(b.stream) #Prints "cse"
print(a.roll) #Prints 101

# Class variables can be accessed using class name also
print(CSStudent.stream) #Prints "cse"