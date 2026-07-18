

a = ["apple","banana","watermelon","papaya"]
a.append("kiwi")


# using index

# for i in range(len(a)):
#      print(a[i])

# using directly on values

# for i in a:
#     print(i)


"""list methods perform multiply functions"""

# .append add on end of list
# .insert add on middle in list
# .remove int remove k liye

n =[1,3,4,5]
n.insert(1,2) # 1 index ma kya insert kara 2 kara 
n.remove(5)
print(n)



a = ["star","moon"]
a[1] = "chand" # index ki value change kardi
print(a)


l = [-23,-5,1,2,3,-1,12,4,-2,-3]
print("positive elements are ")
for i in l:
    if i >=0:
        print(i)
print("negative element are ")
for i in l:
    if i <=0:
        print(i)


n = [123,42,4,22,44,55]
sum = 0
for i in n:
    sum += i

print(sum/len(n))

# s = [12,9,32,4,34,124,35,3432,33,232,444]
# largest = s[0]
# index = 0
# for i in range(len(s)):
#     if s[i] > largest:
#         largest = s[i]
#         index  =i  

# print(f"largest number are {largest}")
    



# k = [12,32,52,55,22,0,3,4,6]
# smallest = k[0]
# idx = 0
# for i  in range(len(k)):
#     if k[i] < smallest:
#         smallest = k[i]
#         idx = i



# print(f"smallest number are {smallest} smallest number index are {idx}")

f = [12,14,2,19,17]
largest1 = f[0]
second =   f[0]

for i in f:
    if i > largest1:
        second = largest1
        largest1 = i
    elif i > second:
        second = i
print(second,largest1)


el = [1,2,3,1,4,5]

for i in range(len(el)-1):
    if el[i] < el[i+1]:
        continue
    else:
        print("your list is not order ")
        break
else:
    print("your list is sorted ")



bt = [1,3,4,2,5,3]
add = []
for i in range(len(bt)-1,-1,-1):
    add.append(bt[i])

print(add)


# m =[]
# for i in range(3):
#     marks = int(input("enter marks --"))
#     m.append(marks)
# print(*m)
# while True:

#     print("1 Add")
#     print("2 Show")
#     print("3 Average")
#     print("4 Exit")

#     choice = input("Enter choice: ")
#     if choice == "1":
#         marks = int(input("add marks --")) 
#         m.append(marks)
        
#     elif choice == "2":
#             for i in m:
#                 print(i)
    
#     elif choice == "3":
#         total= 0
#         for i in m:
#             total+= i
#             avg = total / len(m)
#             print(avg)

#     elif choice == "4":
#         break


# r = []

# for i in range(5):
#     result = int(input("enter marks -"))
#     r.append(result)
# print(r)

# while True:
#     print("1 add")
#     print("2 show")
#     print("3 percentage")
#     print("4 exit")

#     choice = input("enter -")

#     if choice == "1":
#         result = int(input("enter marks -"))
#         r.append(result)
    
#     elif choice == "2":
#         for i in r:
#             print(i)
    
#     elif choice == "3":
#         total = 0
#         for i in r:
#             total += i
#         per = total / (len(r) * 100) * 100
#         print(round(per,2))

 
#         if per >= 60:
#             print("you got 1st division")
#         elif per >= 45:
#             print("you got 2nd division")

#         elif per >= 33:
#             print("3rd division")

#         else:
#             print("FAIL")
#     elif choice == "4":
#         break



# students = []
# for i in range(2):
#     a = input("enter name -")
#     b = int(input("enter marks -"))
#     students.append([a,b])
# print(students)
# print(students[0])

# while True:
#     print("1 Add Student")
#     print("2 Show Student")
#     print("3 Search Student")
#     print("4 Highest Marks")
#     print("5 Exit")

#     choice = input("enter -")

#     if choice == "1":
#         a = input("enter name")
#         b = int(input("enter marks"))
#         students.append([a,b])

#     elif choice == "2":
#         print(students)
#         students.append(b)

#     elif choice == "3":
#         search = input("search name -")
#         for i in students:
#             if i[0] == search:
#                 print(i)
#             else:
#                 print("user not found")
#     elif choice == "4":
#         highest = students[0]
#         for student in students:
#             if student[1] > highest[1]:
#                 highest = student
#         print(highest)
        
#     elif choice == "5":
#         break

# cart1 = []
# for i in range(2):
#     p = input("enter item -")
#     price = int(input("enter item price -"))
#     cart1.append([p,price])

# while True:
#      print("1 add item ")
#      print("2 show")
#      print("3 remove item ")
#      print("4 calculate total bill")
#      print("5 exit")

#      choice = input("enter -")
#      if choice == "1":
#         p = input("add item -")
#         price = int(input("enter item price -"))
#         cart1.append([p,price])

#      elif choice == "2":
#          print(cart1)
#      elif choice == "3":
#          c = input("remove item -")
#          cart1.pop()
       
#      elif choice == "4":
#          total = 0
#          for i in cart1:
#              total += i[1]
#          print("there are total bill sir :",total)

#      elif choice == "5":
#             print("thank you for visiting smartbazar")
#             break



# book = []
# for i in range(2):
#     a = input("add name :")
#     b = int(input("enter contact number :"))
#     book.append([a,b])

# print(book)

# while True:
#     print("1 add contact :")
#     print("2 search contact")
#     print("3 exit")

#     c = input("enter -")
#     if c == "1":
#         a = input("enter name :")
#         b = int(input("enter contact number --"))
#         book.append([a,b])

#     elif c == "2":
#         search = input("searh contact name :")
#         for i in book:
#             if i[0] == search:
#                 print(i)
#             else:
#                 print("contact not found")
#     elif c == "3":
#         break


# exp = []
# for i in range(2):
#     a = int(input("enter expense amount -"))
#     exp.append(a)

# while True:
#     print("1 add expense")
#     print("2 remove expense")
#     print("3 show expense")
#     print("4 avg expense")
#     print("5 highest expense")
#     print("6 total expense")
#     print("7 exit")

#     c = input("enter -")
#     if c == "1":
#         a = int(input("add expense -"))
#         exp.append(a)
#     elif c == "2":
#         r = int(input("remove exp amount  -"))
#         exp.remove(r)

#     elif c == "3":
#         for i in exp:
#             print(i)

#     elif c == "4":
#         avg = 0
#         for i in exp:
#             avg += i
#         print(avg/len(exp))

#     elif c == "5":
#         high = exp[0]
#         for i in exp:
#             if i > high:
#                 high = i
#         print(i)

#     elif c == "6":
#         total = 0
#         for i in exp:
#             total += i
#         print(total)
#     elif c == "7":
#         break

"""tuples in python"""

bn = ("wfdk",234,234,432)
for i in bn:
    print(i)
for i in range(len(bn)):
    print(bn[i])


o = bn.index(234)
print(o)



count = bn.count(234)
print(count)



"""unpacking the values in the var"""
b,n,m = (1,2,3)
print(b,n,m)


"""set"""
s = { "shubham",234,3.2}



print(hash("shubham "))
print(hash((1,23,12)))


"""set traversing"""
a = {1,2,3,4,5}
b = {4,5,6,7,8}
# s = a.unnion(b)
# print(s)

# n = a.intersection(b)
# print(n)

i = a.difference(b )
print(i)

# t = b.symmetric_difference(a) #common part remove karn 2 list
# print(t)


"""dictionary"""
d = {1:32,2:200}
d[1] = 100 # updating
d.update({3:300})
d[4] = 400 # creating a new key and values
del d[4] #  deleting


# print(d)
# hig = d[1]
# for i in d:
#     if d[i] > d[1]:
#         hig = d[i]
# print(hig)

# for i in d:
#     if d[i] == 200:
#         continue
#     print(d[i])
for i in d:
    print(i) # for keys 

for i in d.values():
    print(i)

for i in range(1,len(d)+1):
    print(d[i])

# print(d.items()) # all list items are print




d1 = {1:10,2:20,3:30,4:30}
d2 = {4:40,5:50,6:60}
for i in d2:
    d1[i] = d2[i]
print(d1)


sum = 0
for i in d1:
    sum += d1[i]
print(sum)


a = [1,1,1,3,2,3,2,3,4,4,4,5,5,6,7,8]

dl = {}
for i in a:
    if i in dl.keys():
        dl[i] += 1
    else:
        dl[i] = 1

print(dl)


d1 = {1:10,2:20,3:30,4:30}
d2 = {4:40,5:50,6:60}

# for i in d2:
#     if i in d1.keys():
#         d1[i] += d2[i]
#     else:
#         d1[i] = d2[i]
# print(d1)




d1 = {1:10,2:20,3:30}
d2 = {4:40,5:50,6:60}
for i in d2:
    d1[i] =  d2[i]

print(d1)

 



def k(a):
    re = ""
    for i in range(len(a)-1,-1,-1):
        re += a[i]
    print(re)


def solution(number):
    if number < 0:
        return 0
    
    total = 0
    
    for i in range(number):
        if i % 3 == 0 or i % 5 == 0:
            total += i
    
    return total

print(solution(10))




"""exception handling"""


# a = int(input("num -"))
# try:
#     print(10/a)  
# except ZeroDivisionError :
#     print("sorry you cannot divide by zero")
# print("division complete ")


b = [1,3,4,]
try:
    print(b[3])
except Exception as x:
    print(f"there is an error {x}")
else:
    print("no error you face")

# finally:
#     print("bitch")

print("hey bro whatsapp")


# print("we are hiring the peaple between 10 to 18 age peaples")
# name = input("tell your name -")
# age = int(input("tell your age -"))

# if age < 10 or age > 18:
#     raise ValueError("your age must be between 10 and 18 ")
# else:
#     print( name,"welcome to the fight club")

# print("the club will start soon")

  #error aya toh programme fail hoga isma 




print("we are hiring the peaple between 10 to 18 age peaples")
# name1 = input("tell your name -")
age1 = int(input("tell your age -"))



try:
    if age1 < 10 or age1 > 18:
        raise ValueError("your age must be between 10 and 18 ")
    else:
      print("welcome to the fight club")

except Exception as err:
    print("there is an error in this code",err)

print("the club will start soon")


