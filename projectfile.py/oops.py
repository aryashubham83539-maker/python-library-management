from pathlib import Path
import os

class File_handling:

    def readfileandfolder(self):
      path = Path('') # current folder ka path
      items = list(path.rglob('*'))
      for i , file in enumerate(items):
        print(f"{i+1} : {file}")
    
    def create(self):
      a = input("enter your file name for creation :")
      path = Path(a)
      if Path(path).exists:
        with open(path,'w') as fs:
            n = input("enter your data in your file :")
            fs.write(n)
            print("file create sucessfully .....")

    def delete(self):
     self.readfileandfolder()
     a = input("enter your file name for delete :")
     path = Path(a)
     if Path(path).exists:
        os.remove(path)
        print("file deleted sucessfully...")
     else:
        print("file not exists") 

    def appnd(self):
       self.readfileandfolder()
    
       a = input("enter your file name of append data in your file :")
       path = Path(a)
       if Path(path).exists:
        with open(path,'a') as fs:
            data = input("write your data in your file for appending :")
            fs.write(data)
            print("data append sucessfully .....")

    def chngname(self):
       self.readfileandfolder()
       a = input("enter your file name :")
       path = Path(a)
       if Path(path).exists:
        a = input("enter your new file name :")
        path.rename(a)
        print("File name changed sucessfully....")
    
    def content(self):
       self.readfileandfolder()
       a = input("enter file name for read a context :")
       path = Path(a)
       if Path(path).exists:
          with open(path,'r') as fs :
             n = fs.read()
             print(n)

obj = File_handling()


while True:
   print("=== FILE MANAGER ===")
   print("1.show file in your current folder")
   print("2.read file ")
   print("3.createfile")
   print("4.append data ")
   print("5.change file name")
   print("6.delete file ")
   print("7.exit")

   c = input("enter your response :")

   if c == "1":
      obj.readfileandfolder()
   elif c == "2":
      obj.content()
   elif c == "3":
      obj.create()
   elif c == "4":
      obj.appnd()
   elif c =="5":
      obj.chngname()
   elif c == "6":
      obj.delete()
   elif c =="7":
      break
print("programme end thank you !!!!")
      
      

      



     


    

