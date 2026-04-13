
class student:
    roll=" "
    name=" "
    # user define function 
    def setvalue(self, roll,name):
        self.roll=roll
        self.name=name

    def display(self):
        print(self.name,self.roll)

obj=student()

obj.setvalue(12,"zahid")
obj.display()