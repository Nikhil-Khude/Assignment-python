class A:
    def __init__(self):
        print("class A")

class B(A):
    def __init__(self):
        super().__init__()

    def display(self):
        print("Class B")

class c(A):
        def __init__(self):
            super().__init__()

        def display(delf):
            print("class c")             
class D(B,c):

        def __init__(self):
            super().__init__()

        def display(self):
            print("class D")

s1=D()
s1.display()         