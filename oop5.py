class Employee:
    company_name="Ostad company"
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary   #protected variable
    
    def get_salary(self,password):
        if password=="admin":
            print(self._salary)
        else:
            print("Invalid Access!!!")  
                        
    def set_salary(self,password,salary):
        if password=="admin":
            self._salary=salary
            print(f"new salary :{self._salary}")
        else:
            print("Invalid Access!!!")         
    

ob1 = Employee("Zahid Hasan", 50000)
ob2 = Employee("Hasan", 30000)

# ob1._salary=70000
# print(ob1._salary)
ob1.get_salary("admin")

