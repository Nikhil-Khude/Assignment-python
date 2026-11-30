class product:
    def __init__(self,price):
        self.price=price

    def __add__(self,other):
        return self.price + other.price

p1=product(int(input("enter your price")))
p2=product(int(input("enter your price")))

print("total=",p1+p2)