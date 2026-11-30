class employee:
    count=0
    def __init__(self):
        employee.count+=1

    @classmethod
    def display_count(cls):
        print("Total count:-",cls.count)

e1=employee()
e2=employee()
e3=employee()

employee.display_count()