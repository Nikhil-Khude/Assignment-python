class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def avg(self):
        sum=0
        for i in self.marks:
            sum+=i
        print("hii",self.name,"Your TOtal avg score is",sum/3)


s1=student("Nikhil Khude",[99,98,95])
s1.avg()

