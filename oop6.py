class Employee:
    company_name="Ostad company"
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary 
    # when we want to make variable read only but we have same name function with protected variable      
    @property #behave as a variable
    def get_salary(self):
        return self._salary
    
# for analysis not used property decorator here   
ob1=Employee("zahid",40000) 
print(ob1._salary)       
print(ob1.get_salary)
ob1._salary =70000
print(ob1._salary)     