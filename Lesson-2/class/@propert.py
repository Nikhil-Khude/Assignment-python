class student:
    def __init__(self):
        self.__marks=80

    @property
    def get_marks(self):
        return self.__marks

s1=student()
print(s1.get_marks)