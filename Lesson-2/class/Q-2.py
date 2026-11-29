class account:
    def __init__(self,balance,account_no):
        self.balance=balance
        self.account_no=account_no
    
    def creadit(self):
        amt=int(input("Enter Youe Creadit Amt:"))
        self.balance+=amt
        print("Your Available Balance is",self.balance)

    def debit(self):
        amt=int(input("Enter Youe Debit Amt:"))
        self.balance-=amt
        print("Your Available Balance is",self.balance)

b1=account(10000,101)
b1.creadit()