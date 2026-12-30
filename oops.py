#CONSTRUCTOR

class student: 
    def __init__(self, name, marks):
        self.name=name
        self.marks=marks
        print("adding new student database..")


s1=student("krishna", 100) 
print(s1.name, s1.marks) 
                    
s2=student("Radha",101)                   # OBJECT  
print(s2.name, s2.marks)
#____________________________________________________
class car:                     #CLASS
    color="blue"
    brand="mercedes"
car1=car()                    #OBJECT
print(car1.color)
print(car1.brand)

#ATTRIBUTES

