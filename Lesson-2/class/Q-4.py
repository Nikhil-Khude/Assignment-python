class order():
    def __init__(self,item,price):
        self.item=item
        self.price=price

    def __gt__(self,order2):
        return self.price> self.price

order1=order("chips","10")
order2=order("sugar",50)

print(order1>order2)