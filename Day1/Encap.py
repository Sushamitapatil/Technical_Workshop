class Creditcard:
    _instance = None

    def __init__(self,cardno = 0, expiry =  "00-00", pin = 0, cvv = 0, cardholder = ""):
        self.__cardno = cardno
        self.__expiry = expiry        
        self.__pin = pin
        self.__cvv = cvv
        self.__cardholder = cardholder

    def get_cardno(self): return self.__cardno
    def get_expiry(self): return self.__expiry
    def get_pin(self): return self.__pin
    def get_cvv(self): return self.__cvv
    def get_cardholder(self): return self.__cardholder
    def set_cardno(self, cardno): self.__cardno = cardno
    def set_expiry(self): self.__expiry = expiry
    def set_pin(self): self.__pin = pin
    def set_cvv(self): self.__cvv = cvv
    def set_cardholder(self): self.__cardholder = cardholder
    def __str__(self):
        return "\nCard Number: " + str(self.__cardno) + "\nExpiry: " + self.__expiry + "\nPin: " + str(self.__pin) + "\nCVV: " + str(self.__cvv) + "\nCard Holder: " + self.__cardholder

c1 = Creditcard(12344, pin = 1010, cardholder = "Nanda")
#c1.register(12344, "11-25", 1010, 123444, "Nanda")
c2 = Creditcard(12346, pin = 1011,cvv= 12444,cardholder= "Manisha")
#c1.register(12346, "10-25", 1011, 12444, "Manisha")
#c1.__pin=0000 # Not updated
#c1.set_pin=0000 #Updated
print(c1)
print(c2)

"""    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Creditcard, cls).__new__(cls)
        return cls._instance
    def register(self, cardno, expiry, pin, cvv, cardholder):
        self.__cardno = cardno
        self.__expiry = expiry        
        self.__pin = pin
        self.__cvv = cvv"""
        #self.__cardholder = cardholder 