from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        self.amount = amount
        print("default payment amount")
class Creditcard(Payment):
    def pay(self,amount):
        self.amount = amount
        print(f" amount {amount} is payed from the creditcard")
class Upitrasections(Payment):
    def pay(self,amount):
        self.amount = amount
        print(f"amount{amount} is payed via upi transections")
class cash(Payment):
    pass
credit = Creditcard()
upi = Upitrasections()
phonepay = cash()
phonepay.pay(700)
credit.pay(300)
upi.pay(4000)