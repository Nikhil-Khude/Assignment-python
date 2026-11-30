class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def __gt__(self,other):
        return self.marks >other.marks

    def __lt__(self, other):
        return self.marks<other.marks

    def __eq__(self, other):
        return self.marks == other.marks

    def __add__(self, other):
        return self.marks + other.marks

    def __sub__(self, other):
        return self.marks - other.marks

    def __mul__(self, other):
        return self.marks * other.marks

s1=student("Nikhil",99)
s2=student("pratik",70)

print(s1>s2)
print(s1<s2)
print(s1==s2)
print(s1+s2)
print(s1-s2)
print(s1*s2)
