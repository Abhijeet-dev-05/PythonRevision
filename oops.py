# # # # class Student:
# # # #     '''Student Description'''
# # # #     def __init__(self):
# # # #         self.name="Abhijeet"
# # # #         self.usn="1by23is006"
# # # #         self.college='BMSIT'

# # # #     def show(self):
# # # #         print(self.name)
# # # #         print(self.usn)
# # # #         print(self.college)

# # # #     def function(self):
# # # #         self.show()        

# # # # print(Student.__doc__)

# # # # s=Student()
# # # # print(s.name)
# # # # s.show()
# # # # s.function()



# # # # class Student:
# # # #     def __init__(self,name,age):
# # # #         self.x=name
# # # #         self.y=age
# # # #         print(id(self))
# # # #     def m1(self):
# # # #         print(self.x)
# # # #         print(self.y)
# # # #         print(id(self))    

# # # # s1=Student('Abhijeet',21)
# # # # print(id(s1))
# # # # s2=Student("Anand",21)
# # # # print(id(s2))


# # # class Movie:
# # #     def __init__(self,name,hero):
# # #         self.name=name
# # #         self.hero=hero
# # #     def show(self):
# # #         print(self.name)
# # #         print(self.hero)


# # # movies=[Movie('Dhurandar','Ranveer Singh'),Movie('Tiger','Salman Khan')]

# # # for movie in movies:
# # #     movie.show()
# # #     print()


# # class Student:
# #     def m1(self):
# #         self.name='Abhijeet'
# #         print(self.name)

# # s=Student()
# # s.name='Badal'

# # print(s.name)
# # s.m1()
# # print(s.name)



# # class Test:
# #     def __init__(self):
# #         self.a=10
# #         self.b=20
# #         self.c=30
# #         self.d=40
# #     def m1(self):
# #         del self.b

# # t=Test()
# # t.m1()
# # del t.a
# # print(t.__dict__)



# # class Test:
# #     a=10
# #     def __init__(self):
# #         self.a=21

# # print(Test.a)
# # t=Test()
# # print(t.a)



# # class Test:
# #     a=10
# #     def __init__(self):
# #         self.b=20


# # t1=Test()
# # t1.b=777
# # t1.a=888
# # t2=Test()
# # print(t1.a,t1.b)
# # print(t2.a,t2.b)


# # class Test:
# #     a=10
# #     def __init__(self):
# #         Test.b=20
# #     def m1(self):
# #         Test.c=30
# #     @classmethod
# #     def m2(cls):
# #         cls.d=90
# #         Test.e=40
# #     @staticmethod
# #     def m3():
# #         Test.f=50

# # t=Test()
# # t.m2()
# # print(Test.e)
# # t.m1()
# # print(Test.c)


# # class Test:
# #     def __init__(self):
# #         print("Hello Wold")

# # t=Test()

# class Test:
#     a=10
#     def __init__(self):
#         print(Test.a)
#     def m1(self):
#         print(Test.a)
#     @classmethod    
#     def m2(cls):
#         print(cls.a)        
#     @staticmethod
#     def m3():
#         print(Test.a)

# t=Test()
# t.m1()
# t.m2()
# t.m3()


# #Banking Application:>>>
# import sys
# class Customer:
#     '''Banking Application'''
#     def __init__(self,name,balance=0.0):
#         self.name=name
#         self.balance=balance
#     def deposit(self,amount):
#         self.balance+=amount
#         print('Balance after deposit:>>',self.balance)
#     def withdraw(self,amount):
#         if(amount>self.balance):
#             print('Not Sufficient Balance')
#             sys.exit()
#         self.balance-=amount
#         print('Balance after withdraw',self.balance)


# print('Welcome To Our Banking Application')
# name=input('Enter the name of the customer:>>')
# c=Customer(name)
# while True:
#     print('d-Deposit\nw-Withdraw\ne-exit')
#     op=input('Enter the option:>>').lower()
#     if(op=='d'):
#         amount=float(input("Enter the amount to deposit:>>"))
#         c.deposit(amount)
#     elif(op=='w'):
#         amount=float(input('Enter the amount to withdraw:>>'))
#         c.withdraw(amount)
#     elif(op=='e'):
#         print('Thank You')    
#         sys.exit()
#     else:
#         print('Choose Valid Option')   

#Setter and Getter Methods:>>

# class Student:
#     def setName(self,name):
#         self.name=name
#     def getName(self):
#         return self.name
# s=Student()
# s.setName('Abhijeet')        
# print(s.getName())


#Class Method:>>Only contain the static Variable:>>

# class Animal:
#     legs=4
#     @classmethod
#     def walk(cls,name):
#         print(f'{name} Wlak with the {cls.legs} legs')
# Animal.walk('Dog')        
# Animal.walk('Cow')


#Acessing Member of one class to another class:>>>
# class Employee:
#     def __init__(self,eno,name,salary):
#         self.eno=eno
#         self.name=name
#         self.salary=salary
#     def display(self):
#         print(self.eno)
#         print(self.name)
#         print(self.salary)


# class Test:
#     def modify(e):
#         e.salary+=1000
#         e.display()

# e=Employee(101,'Abhijeet',1000)
# Test.modify(e)


# Inner Class:>>

# class Outer:
#     def __init__(self):
#         print('Outer Class Created')
#     class Inner:
#         def __init__(self):
#             print('Inner Class Created')   
#         def m1(self):
#             print('Inner Class Method')    


# o=Outer().Inner().m1()



# class Human:
#     def __init__(self):
#         self.name='Abhijeet'
#         self.head=self.Head()
#         self.brain=self.head.Brain()

#     def display(self):
#         print(f'Hello {self.name}')
#         self.head.talk()
#         self.brain.think()


#     class Head:
#         def talk(self):
#             print('Talking')
#         class Brain:
#             def think(self):
#                 print('Thinking')            


# h=Human()
# h.display()


#Composition(HAS A RELATIONSHIP):>>By using the class name and creating object we can access the member of one class to another class.

# class Engine:
#     a=10
#     def __init__(self):
#         self.b=20
#     def m1(self):
#         print('Engine Specific Functionality')    


# class Car:
#     def __init__(self):
#         self.engine=Engine()
#     def m2(self):
#         print(self.engine.a)
#         print(self.engine.b)
#         self.engine.m1()

# c=Car()
# c.m2()


# class Car:
#     def __init__(self,name,model,color):
#         self.name=name
#         self.model=model
#         self.color=color
#     def getinfo(self):
#         print(self.name)
#         print(self.model)    
#         print(self.color)


# class Employee:
#     def __init__(self,eno,name,car):
#         self.eno=eno
#         self.name=name
#         self.car=car
#     def empinfo(self):
#         print(self.eno)
#         print(self.name)
#         self.car.getinfo()

# c=Car('Innova',2018,'White')
# e=Employee(101,'Abhijeet',c)
# e.empinfo()
        


# class Parent:
#     a=10
#     def __init__(self):
#         self.b=20
#     def m1(self):
#         print('Parent Instance Method')  
#     @classmethod      
#     def m3(cls):
#         print('Parent class method')
#     @staticmethod

#     def m4():
#         print('Parent static method')   

# class Child(Parent):
#     pass

# c=Child()
# print(c.a)
# print(c.b)
# c.m1()
# c.m3()
# c.m4()


# class Parent:
#     a=10
#     def __init__(self):
#         self.b=20

# class Child(Parent):
#     c=30
#     def __init__(self):
#         super().__init__()
#         self.d=40
       
# c=Child()
# print(c.a)
# print(c.b)               
# print(c.c)
# print(c.d)



# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def pinfo(self):
#         print(self.name)
#         print(self.age)


# class Employee(Person):
#     def __init__(self, name, age,eno,salary):
#         super().__init__(name, age)
#         self.eno=eno
#         self.salary=salary 
#     def work(self):
#         print('coding Pyhon')    

# e=Employee('Abhijeet',21,101,100000)
# e.pinfo()     
# e.work()   


#super method:>>>


# class Parent:
#     def __init__(self,name,age):
#         self.age=age
#         self.name=name
#     def display(self):
#         print(self.name)
#         print(self.age)    
# class Child(Parent):
#     def __init__(self, name, age,salary):
#         super().__init__(name, age)
#         self.salary=salary
#         super().display()

# c=Child('Abhijeet',21,10000)



# class A:
#     def m1(self):
#         print('A class Method')

# class B(A):
#     def m1(self):
#         print('B class Method')

# class C(B):
#     def m1(self):
#         print('C class Method')

# class D(C):
#     def m1(self):
#         print('D class Method')
#         super().m1()
# d=D()
# d.m1()        
    

#Duck Typing in Python:>>>>(Concept of the polymorphism.)

# class Laptop:
#     def build(self):
#         print('Laptop builds')

# class Desktop:
#     def build(self):
#         print('Desktop builds')  


# class Coder:
#     def work(self,machine):
#         machine.build()

# l=Laptop()
# d=Desktop()
# c=Coder()
# c.work(l)
# c.work(d)


#Operator Overloading:>>>


# class Book:
#     def __init__(self,pages):
#         self.pages=pages
#     def __add__(self, other):
#         return self.pages+other.pages


# b1=Book(100)
# b2=Book(200)
# print(b1+b2)


# class Test:
#     def __init__(self):
#         print('Hello World')
#     def __str__(self):
#         return 'Test Object'
# t=Test()       
# print(t) 

# Abstract class  and method Concept 
# from abc import *
# class Parent(ABC):
#     @abstractmethod
#     def m1(self):
#         pass
#     @abstractmethod
#     def m2(self):
#         pass
# class Child(Parent):
#     def m1(self):
#         print('M1 method') 
#     def m2(self):
#         print('M2 method')       

# c=Child()



# class Test:
#     _x=10
#     def __init__(self):
#         self._b=20

# t=Test()
# print(t._x)
# print(t._b)



# # class Test:
# #     __x=10
# #     def __init__(self):
# #         self.__b=30
# # t=Test()
# # print(t._Test__x)



# import datetime

# today=datetime.datetime.now()
# print(today,type(today))

# s=str(today)
# print(s)

# r=repr(today)
# print(r)

# e=eval(r)
# print(e)

# print("hello World")
# try:
#     print(10/0)
# except ZeroDivisionError as msg:
#     print('Error',msg) 
# print('Terminated') 



# print('Hello World')

# try:
#     print(10/0)
# finally:
#     print('Finnaly block')    


# print('Hello World')

# try:
#     print('Hello Abhijeet')
# except:
#     print('Except block')    
# else:
#     print('Else Block')    
# finally:
#     print('Finally Block')    



#USer Defined Exception:>>
# class TooYoungException(Exception):
#     def __init__(self,msg):
#         self.msg=msg


# class TooOldException(Exception):
#     def __init__(self,msg):
#         self.msg=msg

# age=int(input('Enter the age:>>'))

# if(age<=18):
#     raise TooYoungException('Age for education,Not Marraige')
# elif(age>=60):
#     raise TooOldException('Age for moksh,Not for Marriage')
# else:
#     print('Eligible for the marriage')



# import logging

# logging.basicConfig(filename='log.txt',level=logging.INFO)
# logging.info('New Request Came')

# try:
#     x=int(input())
#     y=int(input())
#     print(x/y)
# except ZeroDivisionError as msg:
#     print(msg)
#     logging.exception(msg)
# except ValueError as msg:
#     print(msg)    
#     logging.exception(msg)

# logging.info('Program Completed')



#Debugging:>>

# x=10
# assert x>=10,'Hi'
# assert x<10,'Bye'
# print(x)































