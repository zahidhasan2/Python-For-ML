# single inheritance

class Grandfather:
    def __init__(self, grandfather_name):
        self.grandfather_name = grandfather_name

    def show_grandfather(self):
        print(f"Grandfather's name: {self.grandfather_name}")

class Father(Grandfather):
    def __init__(self, grandfather_name, father_name):
        super().__init__(grandfather_name) 
        self.father_name = father_name

    def show_father(self):
        print(f"Father's name: {self.father_name}")


person = Father("Abdullah", "Karim")

person.show_grandfather() 
person.show_father()       
