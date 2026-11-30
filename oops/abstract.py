  #using function

# class add():
#     a=10
#     b=20
#     print(a+b)

# add()



from abc import ABC,abstractmethod 
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class dog:
    def sound(self):
        print("dog barks")
obj=dog()
obj.sound()


# from abc import ABC ,abstractmethod
# class payment(ABC):
#     @abstractmethod
#     def  make_payment(self,amount):
#         pass
# class card(payment):
#     def make_payment(self, amount):
#         print("amount:-",amount)
# class upi(payment):
#     def make_payment(self, amount):
#         print("UPI amount:",amount)

# class netbanking(payment):
#     def make_payment(self, amount):
#         print("net banking:",amount)

# payment1=card()
# payment1.make_payment(1000)

# payment2=upi()
# payment2.make_payment(5000)

# payment3=netbanking()
# payment3.make_payment(50000)


 