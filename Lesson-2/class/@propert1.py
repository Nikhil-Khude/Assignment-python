class student:
    def __init__(self):
        self.__salry=40000


    @property
    def salary(self):
        return self.__salry


    @salary.setter
    def salary(self,salary):
        self.__salry=salary


s1=student()
print(s1.salary)
s1.salary=10000
print(s1.salary)