class parent:
    def get_name(self):
        print("My name is Nikhil")

class child(parent):
    def display_course(self):
        print("I am studying MCA")

s1=child()
s1.get_name()
s1.display_course()