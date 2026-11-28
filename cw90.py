class Vehicle():
    def __init__(self,max_speed,mileage):
        self.max_speed=max_speed
        self.mileage=mileage

    def display(self):
        print(self.max_speed)
        print(self.mileage)

v1=Vehicle(250,15)
v1.display()
v2=Vehicle(120,45)
v2.display()