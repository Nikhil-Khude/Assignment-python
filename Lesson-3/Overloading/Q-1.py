class student:
    def __init__(self,marks):
        self.marks=marks

    def __add__(self, other):
        return self.marks + other.marks

n1=student(96)
n2=student(50)
print(n1 + n2)
        