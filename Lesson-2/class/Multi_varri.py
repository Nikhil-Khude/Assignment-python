class student:
    def __init__(self,name,salary):
        self.__name=name
        self.__salary=salary

    def get_name(self):
        return self.__name


    def set_name(self,name):
        self.__name=name

    def get_salary(self):
            return self.__salary

    def set_salary(self,salary):
            self.__salary=salary

e1=student("Nikhil",1000)
print(e1.get_name()) 
print(e1.get_salary())

e1.set_name("Mohit")
e1.set_salary(500000)

print(e1.get_name()) 
print(e1.get_salary())

    
    