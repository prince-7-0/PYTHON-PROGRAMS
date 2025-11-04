class BankAccount:
    def __init__(self,Accno,AccName,ifscCode,Balance):
        self.Accno = Accno
        self.AccName = AccName
        self.ifscCode = ifscCode
        self.Balance = Balance
        
    def display(self):
        print("My Accno is:",self.Accno)
        print("My AccName is:",self.AccName)
        print("my ifscCode is:",self.ifscCode)
        print("My Balance is:",self.Balance)

    def withdraw(self,amount):
        self.Balance = self.Balance - amount

    def deposit(self,amount):
        self.Balance = self.Balance + amount

    def checkbalance(self):
        print("Current balance:",self.Balance)

obj1 = BankAccount("123456710","Aditya","SBIN00100",10000)

obj1.display()
print()

obj1.withdraw(2000)
obj1.checkbalance()
obj1.deposit(25000)
obj1.checkbalance()
