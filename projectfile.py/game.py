# from pynput.mouse import Controller
# from pynput.keyboard import Controller
# def controll_mouse():
#    mouse = Controller()
#    mouse.position = (500, 200)

# # controll_mouse()

# def controll_key():
#     key = Controller()
#     key.type("hello friend")
# # controll_key()


# from pynput.keyboard import Listener

# def writetofile(key):
#     keydata = str(key)
#     with open("demofile.txt","a") as f:
#       f.write(keydata)

# with Listener(on_press=writetofile) as l:
#     l.join()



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
        else:
           print("no such file exists")
    except Exception as err:
        print(f"an exception occured as {err}")

    @classmethod
    def update(cls):
       with open(cls.database,'w') as fs:
          fs.write(json.dumps(Bank.data))

    @classmethod
    def account(cls):
       alpha = random.choices(string.ascii_letters,k= 3)
       nums = random.choices(string.digits,k = 4)
       spchr = random.choices("@#$&*",k = 1)
       id = alpha + nums + spchr
       random.shuffle(id)
       return "".join(id)


    
    
    def createaccount(self):
        info = {
           "name" : input("tell your name :"),
           "age" : int(input("tell your age :")),
           "email" : input("tell your email :"),
           "pin" : int(input("tell your 4 number pin :")),
           "accountNo." : Bank.account(),
           "balance" : 0   
        }
        if info["age"] < 18 and len(str(info["pin"])) !=4:
           print(" sorry you cannot create your account ...")
        else:
           print("account has been create sucessfully...")

           for i in info:
              print(f"{i} : {info[i]}")
           print("Note down your account number ")

           Bank.data.append(info)
           Bank.update()

    def deposit(self) :
       account = input("tell your account number :")
       pin = int(input("tell your pin :"))

       userdata = [i for i in Bank.data if i["accountNo."] == account and i['pin'] == pin ]
       if   userdata == False:
          print("no data found")
       else:
          amount = int(input("how much money do you want to deposit :"))
          if amount > 10000 or amount <=0 :
             print("sorry you cannot deposit money please deposit less than 10000 or 0 above")
          else:
             userdata[0]['balance'] += amount
             Bank.update()
             print("deposit has been sucessfully .....")

    def withdrawl(self):
        account = input("tell your account number :")
        pin = int(input("tell your pin :"))

        userdata = [i for i in Bank.data if i["accountNo."] == account and i['pin'] == pin ]
        if userdata == False:
           print("no data found")
        else:
           amount = int(input("how much money do you want to withdrew :"))
           if amount > 10000 or amount <=0:
              print("sorry you cannot withdrew amount...")
           else:
              userdata[0]['balance'] -= amount
              Bank.update()
              print("amount withdrawl sucessfully .....")

    def details(self):
       account = input("tell your account number :")
       pin = int(input("tell your pin :"))

       userdata = [i for i in Bank.data if i["accountNo."] == account and i['pin'] == pin ]
       for i in userdata[0]:
          print("your information are \n\n")
          print(f"{i} : {userdata[0][i]}")
      
    def updatedetails(self):
       account = input("tell your account number :")
       pin = int(input("tell your pin :"))

       userdata = [i for i in Bank.data if i["accountNo."] == account and i['pin'] == pin ]
       
       if userdata == False:
          print("no such user found")
       else:
          print("you cannot change the age , account number , balance ")

          print("fill the details for change or leave it empty if no change")
      
          newdata = {
             "name" : input("please tell new name or press enter :"),
             "email" : input("please enter new email or press enter :"),
             "pin" : input("enter new pin or press enter to skip :")
             
          }

          if newdata['name'] == "":
             newdata['name'] = userdata[0]['name']
          
          if newdata["email"] == "":
             newdata['email'] = userdata[0]['email']
          
          if newdata['pin'] == "":
             newdata['pin'] = userdata[0]['pin']

          newdata['age'] = userdata[0]['age']

          newdata['accountNo.'] = userdata[0]['accountNo.']
          newdata['balance']  = userdata[0]['balance']

          if type(newdata['pin'])== str:
             newdata['pin'] = int(newdata['pin'])


          for i in newdata:
             if newdata[i] == userdata[0][i]:
                continue
             else:
                userdata[0][i] = newdata[i]

          Bank.update()
          print("details update sucessfully .....")

    def delete(self):
       account = input("tell your account number :")
       pin = int(input("tell your pin :"))

       userdata = [i for i in Bank.data if i["accountNo."] == account and i['pin'] == pin ]
       if userdata == False:
          print("no data found")
       else:
          check = input("press y if you actually want to delete the account or press n :")
          if check == "n":
             pass
          else:
             index = Bank.data.index(userdata[0])
             Bank.data.pop(index)
             print("account deleted sucessfully")
             Bank.update()


          
          
       
             
             
 



       

  


user = Bank()

print("press 1 for creating an account")
print("press 2 for deposit money in the bank ")
print("press 3 for withdrawing the money")
print("press 4 for details")
print("press 5 for updating the details")
print("press 6 for deleting your account")

c = input("tell your response :")

if c == "1":
    user.createaccount()
if c == "2":
   user.deposit()
if c == "3":
   user.withdrawl()
if c == "4":
   user.details()
if c == "5":
   user.updatedetails()
if c == "6":
   user.delete()