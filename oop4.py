
class student:
    school_name = "ABC School" # class variable
    def __init__(self,name,roll): #instance method
        self.name=name # instance variable
        self.roll=roll

    @classmethod
    def get_school(cls): #class method ...jokhon kono common part thake tokhon class method use kori
        print(cls.school_name)


c1=student("karim",234)
#call by instance
c1.get_school()

#acces by class name
student.get_school()


#.................................................

# class student:

#     @staticmethod
#     def is_pass(marks):
#         if marks >= 40:
#             return "Pass"
#         else:
#             return "Fail"

# print(student.is_pass(50))  
# print(student.is_pass(30)) 


