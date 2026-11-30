# from abc import ABC ,abstractmethod
# class student(ABC):
#     @abstractmethod
#     def info(self,age):
#         pass
class principla():
    def info(self,age):
        print("student age:",age)

class students():
    def info(self,age):
        print("student age:",age)


o=principla()
o.info(19)
o1=students()
o1.info(20)