class student:
    def get_student(self):
        self.name=input("Enter Your Name:-")
        self.roll_no=int(input("Enter Your Roll-No:-"))

class marks:
    def get_marks(self):
        self.python=int(input("Enter Your Python marks"))
        self.java=int(input("Enter Your java marks"))
        self.adbms=int(input("Enter Your adbms marks"))

class result(student,marks):
    def get_result(self):
        total=self.python + self.java + self.adbms
        per=total/3
        print("Total Percentage:-",per)

s1=result()
s1.get_student()
s1.get_marks()
s1.get_result()
