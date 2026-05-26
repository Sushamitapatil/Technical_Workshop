from abc import ABC, abstractmethod
class Bank(ABC):
    number=0
    balance=1200
    statment = []
    def enq(self): pass
    def withdraw(self,amt): pass
    def deposit(self, amt): pass

    @staticmethod
    def choose(mode):
        if mode == "atm": return ATM()
        elif mode == "wallet": return Wallet()
        else: return Bank()

class ATM(Bank): #Inheritance - Object Resuability
    __pin = 1222
    def enq(self):
        return self.balance
    def withdraw(self,amt):
        user = int(input("Enter your PIN "))
        if user == self.__pin:
            if amt<=self.balance:
                self.balance -= amt
                print("debit ",amt," OK")
                self.statment.append("Debit "+str(amt)+ " Via ATM")
            else: print("Insufficient")
        else: print("Wrong pin")

    def deposit(self,amt):
        self.balance += amt
        print(amt,"Deposited")
        self.statment.append("Credit "+str(amt)+ " Via ATM")

class Wallet(Bank): 
    __upi = 1111
    def enq(self): return self.balance
    def withdraw(self,amt):
        user = int(input("Enter your UPI PIN "))
        if user == self.__upi:
            if amt+10<=self.balance:
                self.balance -= amt+10
                print("debit ",amt," OK")
                self.statment.append("Transfer "+str(amt)+ " Via Wallet")
            else: print("Insufficient")
        else: print("Wrong pin")

print(Bank.choose("atm").enq())
Bank.choose("wallet").withdraw(900)
Bank.choose("atm").deposit(3400)
print(Bank.choose("bank").statment)