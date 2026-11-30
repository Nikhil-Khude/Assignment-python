class file:
    def __init__(Self):
        Self.f=open("demofile.txt","w")
        print("file opend")


    def writedata(self):
        self.f.write("Welcome to Python OOP")
        print("data writen")

    def __del__(self):
        self.f.close()
        print("file closed")

f1=file()
f1.writedata()
del f1

