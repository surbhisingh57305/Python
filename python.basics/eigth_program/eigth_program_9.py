class account:
    def __init__(self,balance,accountno):
        self.balance = balance
        self.accountno = accountno
    
    def debit(self,amount):
        self.balance -=amount
        print("rs.",amount,"was debited")
    def credit(self,amount):
        self.balance +=amount
        print("rs.",amount,"was credited")
        print("total balance=",self.get_balance())
    def get_balance(self):
        return self.balance
    

a1 = account(10,637527352)
print(a1.balance,a1.accountno)
a1.debit(1000)
a1.credit(7000)

