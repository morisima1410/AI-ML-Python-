from abc import ABC ,abstractmethod
class student(ABC):
    @abstractmethod
    def info(self,age,name):
        pass
class principla(student):
    def info(self,age,name):
        print("student age:",age)
        print("student name:",name)

class students(student):
    def info(self,age,name):
        print("student age:",age)
        print("student name:",name)


o=principla()
o.info(21,"sima")
o1=students()
o1.info(20,"janvi")

