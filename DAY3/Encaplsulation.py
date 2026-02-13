class BankAccount:
    def _init_(self,name,accn,balance): #self.name is a class varaiable
        self.name=name
        self.accn=accn
        self.__balance=balance
    def getBalance(self):
        return self.__balance
    def setBalance(set,balance):
        self.__balance=balance
    
    #Main Functions
        acc1=BankAccount("BAVI",123,10)
        print(acc1.getBalance()) #when private values cant be accessed then we use gesters 
                                 # gesters can be initalized multiple times
                                 
        acc1.setbalance(100)
        print(accn1.setBalance())
        