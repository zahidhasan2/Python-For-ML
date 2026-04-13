
# Multiple inheritance

class Mother:
    def __init__(self):
        print("Mother constructor called")

    def show_mother(self):
        print("Mother's side")

class Father:
    def __init__(self):
        print("Father constructor called")

    def show_father(self):
        print("Father's side")

class Child(Mother, Father): 
    def __init__(self):
        Mother.__init__(self)   
        Father.__init__(self)
        print("Child constructor called")

    def show_child(self):
        print("I am the child")


c = Child()
c.show_mother()
c.show_father()
c.show_child()
