class Credit:
    def __init__(self):
        self.__cvv = 122
        self.__limit = 20000
    def trans(self,amt):
        user = int(input("Enter the CVV: "))
        if user == self.__cvv:
            if self.__limit>=amt: print("Transaction",amt,"Successfull via Card")
            else: print("Insufficient Limit")
        else: print("Invalid CVV")
class UPI:
    def __init__(self):
        self.__pin = 9872
        self.__bal = 12000
    def trans(self,amt=0):
        user = int(input("Enter the UPI PIN: "))
        if user == self.__pin:
            if self.__bal>=amt: print("Transaction",amt,"Successfull via UPI")
            else: print("Insufficient Balance")
        else:   print("Invalid UPI Pin")

class Flipkart:
    @staticmethod
    def payment(pay):
        if pay == "Credit": return Credit()
        else: return UPI()

#main Execution
stat = Flipkart.payment("UPI")
print(stat.trans(5000))
stat = Flipkart.payment("Credit")
print(stat.trans(7000))