# Base class
class Shape:
    def area(self):
        print("Calculating Area...........")

# Intermediate class (hierarchical from Shape)
class Triangle(Shape):
    def __init__(self,length,width):
        self.length=length
        self.width=width
    
    def area(self,length,width):
        return 0.5*length* width



# Another base class for hybrid structure
class Color:
    def __init__(self):
        print("Color constructor called")
        
# Final class with hybrid inheritance
class Rectangle(Triangle, Color):  
    def __init__(self,length,width):
        Triangle.__init__(self,length,width)   
        Color.__init__(self)

    def area(self, length, width):
        return length * width


t = Triangle(10,20)
print(t.area(10,20))

r=Rectangle(20,5)
print(r.area(20,5))


