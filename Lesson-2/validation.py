class student:
    def __init__(self):
        self.__marks=75

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self,marks):

        if marks>=0 and marks<=100:
            self.__marks=marks
        else:
            print("Invalid")


s1=student()
print(s1.marks)
s1.marks=120
print(s1.marks)
