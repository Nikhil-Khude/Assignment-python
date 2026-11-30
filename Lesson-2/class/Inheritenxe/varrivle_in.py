class person:
    def __init__(self,name):
        self.name=name

class student(person):
    def __init__(self, name,course):
        self.course=course
        super().__init__(name)

    def display(self):
        print("Name:-",self.name)
        print("Course",self.course)

p1=student("Mohit","IAS")
p1.display()
p1.name="nikhil"
p1.course="MCA"
p1.display()