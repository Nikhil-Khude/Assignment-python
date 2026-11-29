class employee():
    def __init__(self,role,department,salary):
        self.role=role
        self.department=department
        self.salary=salary

    def show(self):
        print("Your Role is:-",self.role)
        print("Your Dept is:-",self.department)
        print("Your Salary is:-",self.salary)

class engineer(employee):
    def __init__(self,name,age):
        self.name=name
        self.age=age
        super().__init__("Engineer","It","5000")

    def show1(self):
        print("Name:-",self.name)
        print("Your Age is:-",self.age)
        print("Your Role is:-",self.role)
        print("Your Dept is:-",self.department)
        print("Your Salary is:-",self.salary)

eng1=engineer("Nikhil","22")
eng1.show1()
        