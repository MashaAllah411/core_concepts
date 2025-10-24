#Four types of inheritance in one example

class Solution:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
    def access(self):
        print(f"Your name is :{self.name}")
        print(f"Your age is :{self.age}")
        
class requirements(Solution):
    def __init__(self,name,age,email,password):
        super().__init__ (name,age)
        self.email=email
        self.__password=password
        
    def accessobj(self):
        self.access()
        print(f"Your mail id:{self.email}")
        print(f"Password is hidden")
    
    def pw(self):
        return f"Your password is {self.__password}"

class data(requirements):
    def details(self):
        self.access()
        print(f"Employee name along with age")
        
class department:
    def depart():
        return f"This department name is 'Human Resource' "
        
class persondetails(Solution,department):
    def __init__ (self,address,phone_number,acc_no,name,age):
        super().__init__(name,age)
        self.address=address
        self.phone_number=phone_number
        self.__acc_no=acc_no
        
    def obj(self):
        print(department.depart())
        self.access()
        print(f"this is the details of this emp {self.name}")
        print(f"Address: {self.address}")
        print(f"Phone number:{self.phone_number}")
    
        
    def security(self):
        print(f"your Account Number is {self.__acc_no}")
        
class publicview(persondetails):
    def showingdata(self):
        return f"{self.access},{self.obj()}"
        
class mentorview(persondetails):
    def showdata(self):
        return  f"{self.access},{self.obj()},{self.security()}"
        
c=publicview(name="masha",age=21,address="neelankarai",phone_number=983232872,acc_no=903289323)
c.showingdata()
print()
c=mentorview(name="masha",age=21,address="neelankarai",phone_number=983232872,acc_no=903289323)
c.showdata()

"""

| Class           | Inherits From            | Type of Inheritance          |
| --------------- | ------------------------ | ---------------------------- |
| `requirements`  | `Solution`               | Single level                 |
| `data`          | `requirements`           | Multi-level                  |
| `persondetails` | `Solution`, `department` | Multiple inheritance         |
| `publicview`    | `persondetails`          | Multi-level                  |
| `mentorview`    | `persondetails`          | Hierarchical (shared parent) |"""