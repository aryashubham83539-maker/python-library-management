from pathlib import Path
import os



def readfileandfolder():
    path = Path('') # current folder ka path
    items = list(path.rglob('*'))
    for i , file in enumerate(items):
        print(f"{i+1} : {file}")


def create():
    a = input("enter your file name for creation :")
    path = Path(a)
    if Path(path).exists:
        with open(path,'w') as fs:
            n = input("enter your data in your file :")
            fs.write(n)
            print("file create sucessfully .....")

def delete():
    readfileandfolder()
    a = input("enter your file name for delete :")
    path = Path(a)
    if Path(path).exists:
        os.remove(path)
        print("file deleted sucessfully...")
    else:
        print("file not exists")
      



def appnd():
    readfileandfolder()
    a = input("enter your file name of append data in your file :")
    path = Path(a)
    if Path(path).exists:
        with open(path,'a') as fs:
            data = input("write your data in your file for appending :")
            fs.write(data)
            print("data append sucessfully .....")

def chngname():
    readfileandfolder()
    a = input("enter your file name :")
    path = Path(a)
    if Path(path).exists:
        a = input("enter your new file name :")
        path.rename(a)
        print("File name changed sucessfully....")

