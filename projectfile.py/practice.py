# from pathlib import Path
# import os

# def showfileandfolder():
#     p = Path('')
#     items = list(p.rglob('*'))
#     for i , items in enumerate(items):
#         print(f"{i + 1} : {items} ")

# def createfile():
#     showfileandfolder()
#     name = input("tell me your file name   :")
#     p = Path(name)
#     if not p.exists():
#        with open(p,'w') as fs:
#            fs.write(name)
#     else:
#         print("file is already exists")
 


# def readfile():
#     showfileandfolder()
#     name = input("which file you want to read -")
#     p = Path(name)
#     if p.exists() and p.is_file():
#         with open(p,'r') as fs:
#             data = fs.read()
#             print(data)
 


# def updatefile():
#     showfileandfolder()
#     file = input("which file you want to update :")
#     p = Path(file)
#     print("press 1 for change file name ")
#     print("press 2 for overwrite a file")
#     print("press 3 for append data ")

#     c = input("enter option -")
#     if c == "1":
#         showfileandfolder()
#         name = input("tell your new file name :")
#         path2 = Path(name)
#         p.rename(path2)

#     elif c == "2":
#         if p.exists() and p.is_file():
#             with open(p,'w') as fs:
#                data = input("tell what you want to write this is overwrite a data :")
#                fs.write(data)
#     elif c == "3":
#         with open(p,'a') as fx:
#             data = input("add you append in your file :")
#             fx.write(data)



# def deletefile():
#     showfileandfolder()
#     name = input("tell your file which you want to delete :")
#     p = Path(name)
#     os.remove(p)


# createfile()









