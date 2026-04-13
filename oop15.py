class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks  # private attribute

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if marks >= 0:
            self.__marks = marks
        else:
            print("Invalid marks")

s = Student("Zahid", 85)
print(s.get_marks())  # Encapsulated access
s.set_marks(90)
print(s.get_marks())


