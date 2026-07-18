# class Car:
#     def __init__(self,color,design):
#         self.color = color
#         self.design = design

#     def show(self):
#         print(f"your car is  {self.color} and design {self.design}")

# bmw = Car("white","suv")
# thar = Car("black","suv")

# bmw.show()
# thar.show()



# class Mobile:
#     def __init__(self,brand,price):
#         self.brand = brand
#         self.price = price
#     def show(self):
#         print(self.brand,self.price)

# apple = Mobile("iphone","80000")
# oppo= Mobile("oppo a22","34000")

# apple.show()
# oppo.show()


# class Student:
#     def __init__(self,name,age,roll):
#         self.name = name
#         self.age = age
#         self.roll = roll

#     def show(self):
#         print(self.name,self.age,self.roll)

# s1 = Student("Rahul",'19','1223')
# s2 = Student("Jatin","23",433)

# s1.show()
# s2.show()


# class Bank:
#     def __init__(self,name,balance):
#         self.name = name
#         self.balance = balance


#     def deposit(self):
#         a = int(input("enter the deposit amount :"))
#         self.balance += a
#         print(f"Updated Balance : {self.balance}")

    
#     def withdraw(self):
#         a = int(input("enter the withdrawl amount :"))
#         if a <= self.balance:
#             self.balance -= a
#             print(f"updated balance : {self.balance}")
#         else:
#             print("insufficient balance ")


#     def show(self):
#         print(self.name)
#         print(f"balance : {self.balance}")

    


# # ach1 = Bank("Jay",1000)
# # ach1.deposit()
# # ach1.withdraw()
# # ach1.show()
# # ach2 = Bank("shubham",5000)
# # ach2.deposit()
# # ach2.withdraw()
# # ach2.show()



# class Room:
#     def __init__(self,location,price):
#         self.location = location
#         self.price = price

#     def show(self):
#         print(f"location : {self.location}")
#         print(f"price of room : {self.price}")


# r1 = Room("kathgodam nainital road",18000)
# r1.show()



    


# class Student :
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     @staticmethod
#     def hi():
#         print("WELCOME STUDENTS ")
    


#     def show(self):
#         print(f"name : {self.name} ")
#         print(f"marks :{self.marks} ")

#     def avg(self):
#         total = 0
#         for i in self.marks:
#             total += i
#         print(f"hi {self.name} your avg score is {total/len(self.marks)}")

# s1 = Student("shubham",[87,34,65])
# s1.show()
# s1.hi()
# s1.avg()


# # update value
# # s1.name = "iron man"
# # s1.avg()



# class Car:
#     def __init__(self):
#         self.acc = False
#         self.brk = False
#         self.clutch = False

#     def start(self):
#         self.cluth = True
#         self.acc = True
#         print("car started ...")


# Audi = Car()
# Audi.start()
        


# class Account:
#     def __init__(self,balance,number):
#         self.balance = balance
#         self.number = number

#     def show(self):
#         print(f"your balance :{self.balance}")
#         print(f"accoount number : {self.number} ")

#     def debit(self):
#         a = int(input("enter your debit amount :"))
#         self.balance -= a
#         print(f"Rs.. {a} was debited")

#     def credit(self):
#         c = int(input("enter credit amount :"))
#         self.balance += c
#         print(f"Rs..{c} was credited")


# ac1 = Account(5000,3243243)
# ac1.show()
# ac1.debit()
# ac1.credit()
    

class Employee:
    company = "Google"
    print(f"=== {company} === ")

    def __init__(self,name,salary):
        self.name = name 
        self.salary = salary
    
    def show(self):
        print(f"name : {self.name}")
        print(f"salary : {self.salary}")
    
    

    def yearly_salary(self):

        print(f"YOUR ANNUAL SALARY IS : {self.salary*12}")


emp1 = Employee("Rahul",30000)
emp1.show()
emp1.yearly_salary()

    
        

class Cal:
    def __init__(self,a,b):
        self.a = a
        self.b = b
    
    def add(self):
        print(self.a + self.b)

    def sub(self):
        print(self.a - self.b)

ob1 = Cal(19,21)
ob1.add()

obj2 = Cal(45,23)
obj2.sub()

    
    

# class ATM:
#     def __init__(self,balance):
#         self.balance = balance

#     def deposit(self):
#         a = int(input("enter deposit amount :"))
#         self.balance += a
#         print("Amount Deposited Successfully....")


#     def withdrew(self):
#         w = int(input("enter your withdrawl amount :"))
#         if w <= self.balance:
#             self.balance -= w
#             print("withdrawl sucessfully...")
#         else:
#             print("insufficient balance")
        

#     def check_balance(self):
#         print(f" YOUR CURRENT BALANCE : {self.balance}")


# user1 = ATM(5000)



# print("\n1 DEPOSIT ")
# print("2 WITHDRAW")
# print("3 BALANCE")
# print("4 EXIT")

# while True:

#    c = input("enter your option :")
    
#    if c == "1":
#       user1.deposit()

#    elif c == "2":
#        user1.withdrew()

#    elif c == "3":
#      user1.check_balance()
    
#    elif c == "4":
#        break



class Animal:
    name = "lion" # class attribute

    def __init__(self,age): 
     self.age = age # instance attribute


    
    def show(self): # instance method
         print(f"your age is {self.age}")

    @classmethod
    def hello(cls):
        print("how are you brother") # class method targets location of class

    # static method
    @staticmethod
    def static():
        print("hey")


h = Animal(23)
h.hello()
h.show()
h.static()


"""INHERITANCE IN OOPS"""

class Parents: # super class / parents class
    a = "hello im class attribute"
    def elliot(self):
        print("fuck society")


class Child(Parents): # subclass / child class
    pass

obj = Parents()
print(obj.elliot())
obj2 = Child()
print(obj2.elliot())
print(obj2.a)


"""CONSTRUCTOR IN INHERITANCE"""
  
# class Lion:
#     def __init__(self,name):
#         self.name = name

#     def show(self):
#         print(self.name)

# class Tiger(Lion):
#     pass


# tiger1 = Tiger("sheruu")

# tiger1.show()
    







# class Animal:
#     def __init__(self,name):
#         self.name = name
#     def show(self):
#         print(f"name is {self.name} ")

# class Human(Animal):
#     def __init__(self, name,age):
#         super().__init__(name)
#         self.age = age
     
#     def show(self):
#         print(f"hello your name is {self.name} age {self.age}")
    

   
# person = Human("shubham",18)
# person.show()
# animal1.show()



"""MULTIPLY INHERITANCE"""

class Animal:
    name1 = "lion"
    def __init__(self,name):
        pass

class Human:
    name2 = "elliot"
    def __init__(self ,name,age  ):
        self.name = name
        self.age = age


    def show(self):
        print(f"{self.name}\n{self.age}")
    

class Robots(Human,Animal):
    name3 = "darlene"

obj = Robots("shubham",12)
obj.show()


"""MULTILEVEL INHERITANCE"""


class MainFactory:
    def __init__(self,material,zips): # grand parent class
        self.material = material
        self.zips = zips

    def show(self):
        print(f"{self.material} {self.zips}")

class BhopalFactory(MainFactory):  # parent class
    def __init__(self, material, zips,color):
        super().__init__(material, zips)
        self.color = color 
    
    def show(self):
        print(f"{self.color} {self.zips}") 



class PuneFactory(BhopalFactory): # child class
    def __init__(self, material, zips, color,pocket):
        super().__init__(material, zips, color)
        self.pocket = pocket 



obj = PuneFactory("leather",3,"black",4)
obj.show()





    
"""polymorphism in oops"""

""" 1. method overiding"""

class Animal:
    def show(self):
        print("hello friend")

class Human(Animal):
    def show(self):
        print("how are you")

obj = Human()
obj.show() #  call child class how are you due to method overriding 
    
"""2. Duck typing"""


class Animal:
    def show(self):
        print("i m showing")

class Human:
    def show(self):
        print("i m also showing")

obj = Animal()
obj2 = Human()

obj.show()
obj2.show()



"""ESCAPSULATION"""

# PUBLIC ATTRIBUTES AND METHODS

class Factory:
    a = "hello"
    def show(self):
        print("im freeking good")

class Hld(Factory):
    def show(self):
        print(super().a)

obj = Hld()
obj.show()


# PROTECTED ATTRIBUTE AND METHOD 

class Factory:
    _a = "hello"
    def _show(self):
        print("im freeking good")

class Hld(Factory):
    def show(self):
        print(super()._a)

obj = Hld()
obj.show()


# PRIVATE ATTRIBUTE AND METHOD

class Factory:
    __a = "hello"
    def show(self):
        print(Factory.__a)

obj = Factory()
obj.show()


class Demo:
    def __init__(self):
        self.name = "public memeber" # public
        self._age = 21 # protected
        self.__salary = 23000 # private
    
    def show(self):

           print("Inside the class :") 
           print(f"Public : {self.name}")
           print(f"Protected : {self._age}")
           print(f"Private :{self.__salary}")
    
obj = Demo()
obj.show()



"""Abstraction"""

from abc import ABC,abstractmethod

class abstract(ABC): 
 
    @abstractmethod
    def per(self):
        pass

class Student(abstract):
    def __init__(self,name):
        self.name = name

    def show(self):
        print(f"Name : {self.name}")

    def per(self,x):
        t = sum(x)
        per = t / len(x)
        print(f'percentage : {per}')

        
s1 = Student("shubham")
s1.show()
s1.per([53,74,89,56,80])


        
"""DUNDER METHOD""" # dunder means __

class Animal:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def __str__(self):# print(obj) ye call hojayea
        sum = 0
        return f"hello are you and you name is {self.name}"

    def __add__(self, other): # self pehle obj other is baki k objs used for addition
        sum = 0
        for i in other :
            sum += i.age
        return f"your sum of ages {self.age  +sum}"
    
obj = Animal("tiger",11)
print(obj)
obj2 = Animal("sheru",15)
obj3 = Animal("dolphin",12)
print(obj + (obj2,obj3))


"""DECORATER IN PYTHON"""

class Animal:
    @property
    def show(self):
        print("elliot how  are you :")

obj = Animal()
obj.show




# def decorate(func):
#     def wrapper():
#         print("i will run before the hello ")
#         func()
#         print("i will print after the function")
#     return wrapper


# @decorate
# def hello():
#     print( "i m shubham ")

# hello()


def decorate(func):
    def wrapper(a,b):
        print("the addition to your number are ")   
        func(a,b)
        print("thank you ")

    return wrapper


@decorate
def add(a,b):
    print(f"your total is {a + b}")

add(12,12)


"""args and kwags"""
# args = means arguments jitne arguments hai dedo (tuple)


def add(*args):
    sum = 0
    for i in args:
        sum += i
    print(sum)


add(12,23,43,22,12,12,32)

"""kwargs keyword arguments"""
# kwags = paramentre jo hai dictionary store key and value

def add1(**kwargs):
    sum = 0
    for i in kwargs.values():
        sum += i
    print(sum)



add1(a = 23 , b = 232)


def info(**a):
    for i in a:
        print(f"{i} : {a[i]}")


info(name = "shubham",age = 18,passon = "engineering")


def decorate(para):
    def wrapper(*args,**kwargs):
        print("the addition to your number are ")
        para(*args,**kwargs)
        print("i will run afer the all functions")
    return wrapper

@decorate
def addition(a,b):
    print(f"total sum is {a + b}")

addition(33,23)



""" TURNERY OPERATION""" # if else statement ko ek line ma likhna
a = 12
print("even") if a % 2==0 else print("odd")


""" SET ,LIST,DICTIONARY COMPHREHENSIONS  """

# normal code 

l = []

for i in range(1,21):
    if i % 2 ==0:
        l.append(i)

print(l)


# comphrehension means pura code ko single line ma likhna

l = [i for i in range(1,21) if i % 2==0]
print(l)


d = {i : i*10 for i in range(1,5)}
print(d)

s= {i for i in range(1,11) if i %2==0 }
print(s)
 


"""Lambda functions"""
additon = lambda a,b : a + b

print(additon(12,12)) 


a = lambda a : "even" if a % 2==0 else "odd"
print(a(12))



a = [1,2,3,4,5]

result = map(lambda x : x*2,a)

print(list(result))



# normal mapping

a = [1,2,3,4]

def double(x):
    return x*2

result = map(double,a)

print(list(result))


# filter function in python
# filter jo bi result true hoga usko return kardega
# false ayega toh nhi karega  

def even(x):
    if x %2==0:
        return True
    else:
        return False
    
a = [1,2,3,4,5,6]

result = filter(even,a)

print(list(result))



"""lambda functions in filter"""

 
a = [1,2,3,4,5,6]

result = filter(lambda x : True if x % 2==0 else False ,a )
    
print(list(result))


from moduless import maths

print(add(1,21))



a = lambda x : x*2

print(a(13))

l = [1,2,3,4,5]
result = map(lambda x : x*2,l )
print(list(result))


result1 = map(lambda x : x*x,l)
print(list(result1))


l = [i for i in range(1,5) if i % 2==0]
print(l)




#     def __init__(self,name,roll_no):
#         self.name = name
#         self.roll_no = roll_no

#     def show(self):
#         print(f"Name : {self.name}")
#         print(f"Roll no. :{self.roll_no}")

# class Teacher :
#     def __init__(self,name,subject):
#         self.name  = name
#         self.subject = subject

#     def show(self):
#         print(f"Name : {self.name}")
#         print(f"Subject : {self.subject}")


# class Course_name:
#     def __init__(self,name):
#         self.name = name

#     def show(self):
#         print(f"Course name : {self.name}")

    
# class College:
#     def __init__(self):
#         self.add_student =[]
#         self.add_teacher =[]
#         self.add_course = []

#     def add_students(self,x):
#         self.add_student.append(x)

#     def add_teachers(self,teacher):
#         self.add_teacher.append(teacher)

#     def add_courses(self,course):
#         self.add_course.append(course)

#     def show_students(self):
#         print("\n---Students---")
#         for student in self.add_student:
#             student.show()

#     def show_teachers(self):
#         for teacher in college.add_teacher:
#             print("\n ---teachers---")
#             teacher.show()

#     def show_courses(self):
#         for course in college.add_course:
#             print("\n---Course---")
#             course.show()


# college = College()

# while True:
#     print("1 Add students")
#     print("2 Add teachers")
#     print("3 Add course")
#     print("4 show students")
#     print("5 show teachers")
#     print("6 show course")
#     print("7 exit")

#     c = input("enter choice :")
#     if c == "1":
#         name = input("add name :")
#         roll = int(input("add roll number :"))
#         student = Student(name,roll)
#         college.add_students(student)
         

#     elif c == "2":
#         name = input("enter your name :")
#         subject = input("add subject name :")

#         teacher = Teacher(name,subject)
#         college.add_teachers(teacher)


#     elif c == "3":
#         name = input("enter course name :")
#         course = Course_name(name)
#         college.add_courses(course)

#     elif c == "4":
#         college.show_students()

#     elif c == "5":
#         college.show_teachers()

#     elif c == "6":
#         college.show_courses()


#     elif c == "7":
#         break


# class Contact:
#     def __init__(self,name,number):
#         self.name = name
#         self.number = number
    
#     def show(self):
#         print(f"Name : {self.name}")
#         print(f"Number : {self.number}")


# class Contact_book:
#         def __init__(self):
#             self.contacts = []

#         def add(self,x):
#             self.contacts.append(x)

#         def show_contact(self):
#            print("\n---CONTACTS---")
#            for i in self.contacts:
#                if len(i) == 0:
#                    print("NOTHING ")
#                else:
#                    i.show()   


#         def delete_contact(self,name):
#              for contact in self.contacts:
#                  if contact.name ==name:
#                      self.contacts.remove(contact)
#                      print("Contact delete sucessfully...")
#                  else:
#                      print("contact not found")
                 


               
# phone = Contact_book()


# while True:
#     print("1 add contact")
#     print("2 show contact")
#     print("3 delete contact")

#     c = input("enter choice :")

#     if c == "1":
#       name = input("add contact name :")
#       number = int(input("add contact number :"))
#       print("Contact Add Sucessfully ....")

#       obj = Contact(name,number)
#       phone.add(obj)

#     elif c == "2":
#         phone.show_contact()

#     elif c == "3":
#          name = input("enter contact name")
#          phone.delete_contact(name)

    


"""Bank Management System """

import json
import random
import string
from pathlib import Path
 

class Bank:
    database = 'data.json'
    data = []

    try:
       if Path(database).exists():
          with open(database) as fs:
            data = json.loads(fs.read()) 
    except Exception as err:.
        print(f"error occured as {err} ")

    @classmethod
    def update(cls):
        with open(cls.database,"w") as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def accountgenerate(cls):
        alpha = random.choices(string.ascii_letters,k = 3)
        num = random.choices(string.digits,k = 3)
        spchr = random.choices("!@#$%^&&",k = 1)
        id = alpha + num + spchr
        random.shuffle(id)
        return "".join(id)
    
    def delete(self):
        account = input("tell your account number :")
        pin = int(input("tell you pin :"))

        userdata = [i for i in Bank.data if i["accountNo."] == account and i["pin"] == pin]
        
        if user.data == False:
            print("no data exists")
        else:
            check = input("press y if you actually want to delete the account or press n :")

            if check == "n":
                pass
            else :
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                Bank.update()
                print("account delete sucessfully ...")
    def withdrawl(self):

        account = input("tell your acocount number :")
        pin = int(input("tell your pin :"))

        userdata = [i for i in Bank.data if i["accountNo."] == account and i["pin"] == pin]

        if userdata == False:
            print("sorry no data found :")

        else:
            amount = int(input("tell your withdrawl amount :"))
            if userdata[0] ["balance"] < amount or amount <=0 :
                print("sorry you cannot withdrawl this amount please withdrawl more than 0 ")
            else:
              userdata[0]["balance"] -= amount
              Bank.update()
              print("Amount Withdrew Sucessfully ....")

    
    def showdetails(self):
        account = input("tell your account number : ")
        pin = int(input("tell your pin :"))

        userdata = [i for i in Bank.data if i["accountNo."]== account or i["pin" ]== pin]
        print("Your information are \n\n\n")
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")

    def updatedetails(self):
        account = input("tell your account number : ")
        pin = int(input("tell your pin :"))
 
        userdata = [i for i in Bank.data if i["accountNo."]== account or i["pin" ]== pin]
        if userdata == False:
            print("no such user found")
        
        else:
            print("you cannot change the age , account number , balance")
            print("fill the details for change or leave it empty if no change")

            newdata = {
                "name" : input("tell new name or press enter :"),
                "email" : input("tell your new email or press enter to skip :"),
                "pin" : input("enter new Pin or press enter to skip :")
            }
            
            if newdata["name"] == "" :
                newdata["name"] = userdata[0]["name"]
            
            if newdata["email"] == "" :
                newdata["email"] = userdata[0]["email"]

            if newdata["pin"] == "":
                newdata["pin"] = userdata[0]["pin"]

            newdata["age"] = userdata[0]["age"]
            newdata["accountNo."] = userdata[0]["accountNo."]
            newdata["balance"] = userdata[0]["balance"]

            if type(newdata["pin"]) == str:
                newdata["pin"] = int(newdata['pin'])


            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]
            Bank.update()

            print("details update sucessfully ...")






            

    def createaccount(self):  
        info = {
            "name" : input("tell your name :"),
            "age" : int(input("tell your age : ")),
            "email" : input("tell your email :"),
            "pin" : int(input("tell your pin :")),
            "accountNo." : Bank.accountgenerate(),
            "balance" : 0
        }

        if info["age"] < 18 or len(str(info["pin"])) !=4 :
            print("sorry you cannot create your account :")

        else:
            print("account has been created sucessfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print("please note down your account number")


            Bank.data.append(info)
            Bank.update()


    def deposit(self) :
       account = input("tell your account number :")
       pin = int(input("tell your pin :"))

       userdata = [i for i in Bank.data if i["accountNo."] == account and i['pin'] == pin ]
       if userdata == False:
          print("no data found")
       else:
          amount = int(input("how much money do you want to deposit :"))
          if amount > 10000 or amount <=0 :
             print("sorry you cannot deposit money please deposit less than 10000 or 0 above")
          else:
             userdata[0]['balance'] += amount
             Bank.update()
             print("deposit has been sucessfully .....")        


user = Bank()


print("press 1 for creating an account")
print("press 2 for depositing the money in the bank")
print("press 3 for withdrawing the money")
print("press 4 for details")
print("press 5 for updating the details")
print("press 6 for deleting your account")
print("press 7 for exit ") 

c = input("tell your response :")
if c == "1":
    user.createaccount()
elif c == "2":
    user.deposit()

elif c == "3":
    user.withdrawl()

elif c == "4":
    user.showdetails()

elif c == "5":
    user.updatedetails()

elif c == "6":
    user.delete()