class company:

    company="TCS"

    def __init__(self,name,salary,emp_id):

        self.name=name
        self.__salary=salary
        self.emp_id=emp_id

    def display(self):
        print("Name:-",self.name)
        print("Salary:-",self.__salary)
        print("emp_id:-",self.emp_id)
        print("company:-",self.company)

e1=company("Rahul", "30000", "101")
e1.display()


