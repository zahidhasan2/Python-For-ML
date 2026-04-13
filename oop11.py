
# Multilevel Inheritance

class Grandfather:
    def __init__(self):
        print("Grandfather constructor called")

    def show_grandfather(self):
        print("I am Grandfather")

class Father(Grandfather):  
    def __init__(self):
        super().__init__()
        print("Father constructor called")

    def show_father(self):
        print("I am Father")

class Son(Father):  
    def __init__(self):
        super().__init__()
        print("Son constructor called")

    def show_son(self):
        print("I am Son")


s = Son()
s.show_grandfather()
s.show_father()
s.show_son()
