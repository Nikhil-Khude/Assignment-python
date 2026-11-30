class student:
    def __init__(self):
        self.__age=None

    def get_age(self):
        return self.__age

    def set_age(self,value):
        
        if 1<=value<=100:
            self.__age=value
        else:
            print("Invalid")

    age=property(get_age,set_age)

s1=student()
s1.age=122
print(s1.age)