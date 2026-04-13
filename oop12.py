
# Hierarchical Inheritance

class Parent:
    def __init__(self):
        print("Parent constructor called")

    def show_parent(self):
        print("I am the Parent")

class Child1(Parent):
    def __init__(self):
        super().__init__()
        print("Child1 constructor called")

    def show_child1(self):
        print("I am Child1")

class Child2(Parent):
    def __init__(self):
        super().__init__()
        print("Child2 constructor called")

    def show_child2(self):
        print("I am Child2")


c1 = Child1()
c1.show_parent()
c1.show_child1()

print("---")

c2 = Child2()
c2.show_parent()
c2.show_child2()
