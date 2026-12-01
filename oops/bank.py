# from abc import ABC ,abstractmethod
# class bank(ABC):
#     @abstractmethod
#     def deposit(self):
#         pass
# class sbi(bank):
#     def deposit(self):
#         print("money deposit  in SBI")
    
# class HDFC(bank):
#     def deposit(self):
#         print("money deposit in HDFC.")

# object=sbi()
# object.deposit()

# obj=HDFC()
# obj.deposit()


from abc import ABC ,abstractmethod
class company(ABC):
    @abstractmethod
    def  HR(self,salary):
        pass
class companys(company):
     def  HR(self,salary):
            print("SALARY:",salary)
class emp(company):
     def  HR(self,salary):
            print("SALARY____:",salary)
    
c=companys()
c.HR(50000)
e=emp()
e.HR(10000)
