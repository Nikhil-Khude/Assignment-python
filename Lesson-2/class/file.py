class myfile:
    def __init__(self):
        self.f=open("demo.txt","w")
        print("file opened")

    def writedata(self):
        self.f.write("hello python")
        print("Data Writen")

    def __del__(self):
        self.f.close()
        print("file closed")
f1=myfile()
f1.writedata()

del f1