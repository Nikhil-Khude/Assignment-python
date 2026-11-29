class employee:
    def __init__(self):
        self.__salary=25000

    def get_salary(self):
        return self.__salary

    def set_salary(self,salary):
        self.__salary=salary

e1=employee()
print(e1.get_salary())
e1.set_salary(40000)
print(e1.get_salary())