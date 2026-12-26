class vehicle():
    def __init__(self,vid,vmodel):
        self.vid=vid
        self.vmodel=vmodel


    def display(self):
        print("Vehicle id: ", self.vid)
        print("Vehicle model",self.vmodel)

class bike(vehicle):
    def __init__(self,vid,vmodel,numberplate):
        super().__init__(vid, vmodel)
        self.numberplate=numberplate

    def display(self):
        super().display()
        print("Number Plate: ",self.numberplate)

b1 = bike('id01','model01','123456')
b1.display()