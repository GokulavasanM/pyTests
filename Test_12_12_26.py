#Employee Management

from abc import ABC, abstractmethod
class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass

class Fulltime(Employee):
    def calculate_salary(self):
        salary=30000
        print("Full Time salary :" , salary)
class Partime(Employee):
    def calculate_salary(self):
        hours=4
        rate=300
        salary=(hours*rate)
        print("Partime salary :" , salary)
E1=Fulltime()
E2=Partime()
E1.calculate_salary()
E2.calculate_salary()

# Online Payment System

from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def make_payment(self):
        pass
class UPI(Payment):
    def make_payment(self):
        print("Payment done through UPi")
class creditCard(Payment):
    def make_payment(self):
        print("Payment done through creditCard")
class Netbanking(Payment):
    def make_payment(self):
        print("Payment done through Netbanking")
P1=UPI()
P2=creditCard()
P3=Netbanking()
P1.make_payment()
P2.make_payment()
P3.make_payment()

#Online Food Delivery

class Delivery:
    def deliveryTime(self):
        print("delivery time : 1 to 3 hours")
class NormalDelivery(Delivery):
    def deliveryTime(self):
        time=2
        print("Normal Delivery Time :", time,"hours")
class ExpressDelivery(Delivery):
    def deliveryTime(self):
        time=1
        print("Express Delivery Time :", time,"hours")
D1=NormalDelivery()
D2=ExpressDelivery()
D1.deliveryTime()
D2.deliveryTime()

#Electricity Bill

class Electricity:
    def Cal_bill(self):
        print("Electricity bill differs based on commercial and domestic")
class Domestic(Electricity):
    def Cal_bill(self):
        unit=10
        rate=4
        bill=unit*rate
        print("Domestic bill :" , bill)
class Commercial(Electricity):
    def Cal_bill(self):
        unit=10
        rate=8
        bill=unit*rate
        print("Commercial bill :" , bill)
El1=Domestic()
El2=Commercial()
El1.Cal_bill()
El2.Cal_bill()