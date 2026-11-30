class Academic:
    def study(self):
        print("Study")

class Sports:
    def play(self):
        print("Play")

class student(Academic,Sports):
    def __init__(self):
        super().__init__()

    def display(self):
        print("I am Student")

s1=student()
s1.display()
s1.study()
s1.play()
        