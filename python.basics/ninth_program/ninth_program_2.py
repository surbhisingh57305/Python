class Account():
    def __init__(self,acc_no,acc_password):
        self.acc_no = acc_no
        self.__acc_password = acc_password #by putting two underscores in starting of name we can make that variable private so that nobody can see it

    def reset_pass(self):
        print(self.__acc_pass) #this we can do eve after making it private
acc1 = Account(645565856,8675)
print(acc1.acc_no,acc1.reset_pass)
    