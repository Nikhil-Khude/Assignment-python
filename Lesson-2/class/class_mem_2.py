class bank:

    bank="SBI"

    def __init__(self,Acc_holder,Balance):
        self.Acc_holder=Acc_holder
        self.__Balance=Balance

    def dep_amt(self,amt):
        self.amt=amt
        print(self.__Balance + self.amt)

    def display(self):
        print("ACCOUNT HOLDER:",self.Acc_holder)
        print("BALANCE:-",self.__Balance)
        print("BANK",bank.bank)

c1=bank("Rahul",10000)
c1.dep_amt(5000)
c1.display()