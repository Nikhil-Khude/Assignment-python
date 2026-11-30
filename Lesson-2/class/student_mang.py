class student:
    def __init__(self):
        self.__name=""
        self.__python=0
        self.dsa=0
        self.adbms=0

    def set_marks(self,py,dsa,adbms,name):
        self.__name=name
        self.__python=py
        self.dsa=dsa
        self.adbms=adbms

    def get_total(self):
        total=self.adbms +self.dsa +self.__python
        per=(total/3)

        print("Name:-",self.__name)
        print("Python:-",self.__python)
        print("ADBMS:-",self.adbms)
        print("DSA:-",self.dsa)
        print("Total:-",total)
        print("per:-",per)

s1=student()
s1.set_marks(32,76,98,"Nikhil")
print(s1.get_total())

s2=student()
name=input("Enter Your Name:-")
python=float(input("Enter Your Py.Marks:-"))
adbms=float(input("Enter Your adbms Marks:-"))
dsa=float(input("Enter Your dsa Marks:-"))
s2.set_marks(python,dsa,adbms,name)
print(s2.get_total())