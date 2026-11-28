# class is a blueprint:rules,properties,fuctions
# constructor is a special function used to createobject of class

class Student():
    def __init__(self,roll_no,name):
        self.roll_no = roll_no
        self.name = name

    def displayALL(self):
        print(self.roll_no)
        print(self.name)

s1= Student(1,'Amayra')
s1.displayALL()
s2=Student(2,'Shounak')
s2.displayALL()