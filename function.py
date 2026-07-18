



# n = int(input("fh"))
# for i in range(1,n+1):
#     if n % i ==0:
#         print(i)


# n = int(input("check --"))
# i = 2
# while i <= n//2:
#     if n % i ==0:
#         print("not prime")
#         break
#     i += 1

# else:
#     print("prime")



# def ell(num):
#     if num % 2 == 0:
#         print(num,"even")
#     else:
#         print(num,"odd")

# for i in range(1,11):
#     ell(i)



# def fact(num):
#     for i in range(1,num+1):
#         if num % i == 0:
#             print(i)

# fact(6)


# def prime(n): # 6
#     count = 0
#     for i in range(1,n+1):
#         if n % i == 0:
#             count +=1
#     if count == 2:
#         print("prime number",n)
#     else:
#         print("not prime number",n)

# prime(6)



# def table(n):
#     for i in range(1,11):
#         print(n*i)

# table(5)


# def pallin(num):
#     rev = ""
#     for i in range(len(num)-1,-1,-1):
#         rev += num[i]
#     print(rev)
#     if num == rev:
#         print("pallindrome")
#     else:
#         print("not pallindrome")
    

# pallin("shubham")


# prime(3)

# fact(12)

# def perfect(num):
#     sum1 = 0
#     for i in range(1,num):
#         if num % i == 0:
#             sum1 += i
#     if sum1 == num:
#         print("perfect number",num)
#     else:
#         print("lol")
    

# perfect(3)

# prime(6)
# perfect(4)




# fact(96)

# def sq(n):
#     print(n*n)

# sq(96)



# def reverse(num):
#     rev = ""
#     for i in range(len(num)-1,-1,-1):
#         rev += num[i]
#     print(rev)


# def even(num):
#     if num % 2 ==0:
#         print(num,"even")
#     else:
#         print(num,"odd")
# for i in range(1,21):
#         even(i)

# even(33)



# import random
# num = random. randint(1,10)
# count= 0
# while True:
#     guess = int(input("guess the number you have only 3 tries --"))
#     if num == guess:
#         count += 1
#         print("you won at tries",count)
#         break
#     if num < guess:
#         count +=1 
#         print("go liitle ")
#     elif num > guess:
#         count+= 1
#         print("go higher")


# username = "elliot"
# password1 = "9900"
# while True:
#     a = input("enter username :")
#     if a == username:
#         break
#     else:
#         print("invalid username please try again")
# while True:
#         b = input("enter password :")
#         if b ==password1:
#             print(f"sucessfull login thank you {a}")
#             break
#         else:
#             print("invalid password please try again")


# sum = 1
# for i in range(1,6):
#     sum *= i # har int,, ye hoga 

# print(sum)


# def sum(num,num1=1):
#     for i in range(1,num+1):
#         num1 *= i
#     print(num1)

# sum(5)
# sum(4)

# def add(a,b):
#     print(a+b)
# def minus(a,b):
#     print(a-b)
# def multi(a,b):
#     print(a*b)
# def div(a,b):
#     print(a/b)


"""MY ALL FUNCTIONS"""

# table(43)
# prime(2)
# even(12)
# perfect(2)
# reverse("shubham")
# pallin("racecar")
# sum(5)
# fact(12)
# add(12,12)
# multi(12,5)
# minus(12,2)
# div(12,3)

# student = []
# for i in range(2):
#     a = input("name -")
#     b = int(input("marks -"))
#     student.append([a,b])



# l = []
# s = []
# def deposit(num):
#     amount = int(input("enter amount -"))
#     num.append(amount)
# deposit (l)
# deposit(s)
# print(l)
# print(s)


# def withdrawl(num):
#     b = sum(l)
#     w = int(input("enter withdraw amount -"))
#     if w  <= b:
#         l.append(-w)
#     else:
#         print("insufficient balance")
#     print(l)

# withdrawl(l)

# def balance(num):
#     print(sum(l))

# balance(l)
        
# s = [ 1,1,2,3,2,3,4,1]
# n = []
# for i in s:
#     if i not in n:
#         n.append(i)
# print(n)


# u = [1,2,2,1,2,3,1,3,3,3]
# c = []
# for i in u:
#     if u.count(i) > 1 and i not in c:
#         c.append(i)

# print(c)



# nums = [1,2,3,4]
# n= []
# for i in range(len(nums)-1,-1,-1):
#     n.append(nums[i])

# print(n)

# students = [
#     ["Ram", 78],
#     ["Shyam", 91],
#     ["Aman", 85]
# ]

# high = students[0]
# for i in students:
#     if i[1] > high[1]:
#         high = i
# print(high)



# cart = [
#     ["Shoes", 1200],
#     ["Shirt", 800],
#     ["Watch", 1500]
# ]
# total = 0
# for i in cart:
#     total += i[1]
# print(total)


nums = [1,2,2,3,4,4,5]
u = []

for i in nums:
    if nums.count(i) > 1:
        continue # skip 
    else:
        u.append(i)
print(u)



l = [67,78,90,88,76]
def per(num):
    t = sum(num)
    per = t / len(num)
    print(per)

per(l)

# e = []
# def add(num):
#     a = int(input("add exp -"))
#     num.append(a)
#     for i in num:
#         print(i)

# def total(num):
#     t = 0
#     if len(num) == 0:
#         print("no expense sir")
#     else:
#         t = sum(num)
#         print(t)


# def high(num):
#     if len(num) == 0:
#         print("no expense")
#     else:
#         high = num[0]
#         for i in num:
#             if i > high:
#                 high = i
#         print(high)

# while True:
#     print("1 Add Expense")
#     print("2 show total ")
#     print("3 highest exp")
#     print("4 exit")

#     c = input("enter -")
#     if c == "1":
#         add(e)
#     elif c =="2":
#         total(e)

#     elif c == "3":
#         high(e)

#     elif c == "4":
#         break



a = [1,1,1,3,2,3,2,3,4,4,4,5,5,6,7,8]
l = {}
for i in a:
    if i in l.keys():
        l[i] += 1
    else:
        l[i] = 1

print(l)


ln = [1,3,10,23,54,32]
def max(num):
    h = num[0]
    for i in num:
        if i > h:
            h = i
    return h

print(max(ln))



def cal(a,b):
    
    op = "*","/" ,"-","%","+"
    l = input(f"enter operation {op} :")
    if l == "*":
        print(a*b)
    
    elif l == "/":
      print(a/b)
    elif l == "-":
        print(a-b)
    elif l == "+":
        print(a+b)
    elif l == "%":
        print(a%b)
    else:
        print("invalid operator")

d = {"name":"shubham",
     "age": 18,
     "course": "python"
}

for i in d.values():
    print(i)


    student = {
    "name": "Rahul",
    "age": 20,
    "marks": 85
}
student["city"] = "Delhi"
student["age"] = 21
del student["marks"]
print(student)

# for i in student:
#     if i == "name" or i == "marks":
#         print(student[ i])
    

nums = [1,2,2,3,1,4,2]
new ={}
for i in nums:
    if i in new:
        new[i]+= 1
    else:
        new[i] = 1

print(new)

text = "apple banana apple mango banana apple"
word = text.split()
n = {}
for i in word:
    if i in n:
        n[i] += 1
    else:
        n[i] = 1

print(n)



marks = {
    "Rahul": 78,
    "Aman": 90,
    "Neha": 85
}

highest = 0
student = ""

for key, value in marks.items():

    if value > highest:
        highest = value
        student = key

print(student)

data = {
    "a": 10,
    "b": 20,
    "c": 30
}

sum = 0
for i in data.values():
    sum += i
print(sum)

s =  {
    "name": "Shubham",
    "age": 18,
    "course": "Python"
}
for a, b in s.items():
    print(f"{a} -> {b}")


n= {
    "a": 2,
    "b": 5,
    "c": 8,
    "d": 11
}

for i in n.values():
    if i % 2==0:
        print(i)




studentss = {
    "s1": {
        "name": "Rahul",
        "marks": 80
    },
    "s2": {
        "name": "Aman",
        "marks": 90
    }
}

for a , b in studentss.items():
    if b["name"] == "Rahul":
        print(b["name"])
    elif b["marks"] == 90:
        print(b["marks"])


d  = {
    "a": 1,
    "b": 2,
    "c": 3
}
for a ,b in d.items():
    print(f"{b}:{a}")


d1 = {"a":1, "b":2,"c":4}
d2 = {"c":3, "d":4}
# for i in d2:
#     d1[i] = d2[i]
    
# print(d1)
for i in d2:
    if i in d1.keys():
        d1[i] += d2[i]
    else:
        d1[i] = d2[i]

print(d1)



