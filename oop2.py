
class student:
    roll=""
    name=""

    # constructor
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll

    def display(self):
        print(self.name)
        print(self.roll)

obj=student("zahid",12)

obj.display()