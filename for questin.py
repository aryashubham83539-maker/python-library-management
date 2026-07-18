
# for i in range(1,6):
#     print(i)



# for i in range(1,6):
#     print(i*i)

# for i in range(1,11):
#     if i % 2==0:
# #         print(i)

# sum = 0
# for i in range(1,11):
#     sum += i
# print(sum)


# a = "python"
# reverse = ""
# for i in range(len(a)-1,-1,-1):
#     reverse += a[i]
# print(reverse)

# vowells = "aeiou"
# words = "heisenberg"
# count = 0

# for i in words:
#     if i in vowells:
#         count += 1
# print(f"total vowels in {words} {count}")


# #q7
# """fibonaci"""

# a = 0
# b = 1
# print(a,b)

# for _ in range(8):
#     next_term = a + b
#     print(next_term)
#     a,b= b,next_term

# sum = 1
# for i in range(1,6):
#     sum *= i # har int,, ye hoga 


# print(sum)

# n= int(input("check the prime number --"))
# count = 0
# for i in range(1,n+1):
#     if n % i == 0:
#       count += 1
    
# print(count)

# if count == 2 :
#     print("this is prime number -",n)
# else:
#    print("this is not prime number -",n)





# n = int(input("enter the number -"))
# for i in range(n,0,-1):
#     print(i)

# a = int(input("tell the table which you want -- "))
# for i in range(1,11):
#     print(f"{a}*{i}={a*i}")


# b = int(input("check the factors -"))
# fact = 1
# for i in range(1,b+1):
#     fact *= i

# print(fact)

# osum = 0
# esum = 0
# n = int(input("check the sum of even or odd number -"))
# for i in range(1,n+1): # 10
#     if i % 2==0:
#         esum += i
#     else:
#         osum += i
# print("total sum of even ",esum)
# print("total sum of odd",osum)

# n = int(input("check the prime number --")) # 6
# count = 0
# for i in range(1,n+1):
#     if n % i == 0:
#         count+= 1
#         print(i)

# if count == 2:
#     print("p")
# else:
#     print("not p")



# a = "racecar"
# sum = ""
# for i in range(len(a)-1,-1,-1):
#     sum += a[i]
# print(sum)

# if sum == a:
#     print("pallin")
# else:
#     print("not pallin")


# b = "dhfkshdsas2341234324*^%^$*(^^)"
# alpha = 0
# dig = 0
# spchr = 0

# for i in b:
#     if i .isalpha():
#         alpha += 1
#     elif i.isdigit():
#         dig +=1
#     else:
#         spchr += 1

# print(alpha,dig,spchr)



# d = int(input("check the number pallin or not "))
# copy = d
# rev = 0
# while d > 0:
#     rev = rev * 10 + d % 10
#     d = d//10

# if rev == copy:
#     print("p")
# else:
#     print("n p")

# print(rev)






# a = int(input("Check num pos and not :"))
# if a >= 0:
#     print("positive")
# else:
# #     print("negative")


# p = int(input("check the division :"))

# if p >= 90:
#     print("A rank")
# elif p >=75:
#     print("B rank")
# elif p >=50:
#     print("C rank")
# else:
#     print("jessy you are fail")


# a = [ 1, 23, 432]
# high = a[0]
# for i in range(len(a)):
#     if a[i]> high :
#         high = a[i]
# print(high)


# a = int(input("checking you are eligible for vote or not :"))
# if a >= 18:
#     print("you can vote")
# else:
#     print("you are not eligible for vote")


# a = int(input("check even or odd :"))

# if a % 2==0:
#     print("even",a)
# else:
#     print("odd",a)

# a = input("enter the value -")
# vowel = "aeiou"
# conso = "bnghswr"
# for i in a:
#     if i in vowel:
#         print("vowel hai")
#     elif i in conso:
#         print("consonant")

# l = [ 1,2,4,5,6,7,13,45]
# e_c = 0
# o_c =0
# for i in l:
#     if i % 2==0:
#         e_c +=1
#         print("even",i)
#     else:
#         o_c += 1
#         print("odd",i)

# l = [1,24,53,65,34,35]
# m = max(l)
# mi = min(l)
# print(m)
# # print(mi)

# p = int(input("check the prime or not --"))
# c = 0
# for i in range(1,p+1):
#     if p % i == 0:
#         c += 1
#         print(i)
# if c == 2:
#     print("prime number ")
# else:
#     print("not a prime number")


# while True:
#     password = "12390"
#     pas = input("enter password :")
#     if pas == password:
#         break
#     else:
#         print("invalid password")


# n = int(input("check --"))
# i = 0
# re = 0
# while n > 0:
#     re = re * 10 + n % 10
#     n = n // 10
# print(re)


# a = 234321232432123
# count = 0
# i = 0
# re = 0
# while a > i:
#     re = re * 10 + a% 10
#     count += 1
#     a = a// 10
# print(count)


# a = 12345
# i = 0
# sum = 0
# while a > i:
#     sum += a%10
#     a = a//10
# print(sum)

# p = int(input("check pallin or not --"))
# copy = p
# i = 0
# re = 0

# while p > i:
#     re = re * 10 + p%10
#     p = p//10
# print(re)

# if re == copy:
#     print("pallin")
# else:
#     print("bitch")




# def e_check(num):
#     if num % 2==0:
#         print(num,"even")
#     else:
#         print(num,"odd")
# e_check(13)


# def p(num):
#     count = 0
#     for i in range(1,num+1):
#         if num % i == 0:
#             count += 1
#             print(i)
#     if count == 2:
#         print("prime")
#     else:
#         print("not prime")


# p(7)

# def lar(a,b,c):
#     if a > b:
#         print("largest",a)
#     elif b > c:
#         print("largest",b)
#     else:
#         print("largest",c)

# lar(10,25,75)

# def pallin(num):
#     re = ""
#     for i in range(len(num)-1,-1,-1):
#         re += num[i]
#     print(re)
#     if re == num:
#         print("pallindrome",num)
#     else:
#         print("not pallindrome",num)

# # pallin("123")


# def vo(num):
#     vowels = "aeiou"
#     count = 0
#     for i in num:
#         if i in vowels:
#             count += 1
#     print(count)

# def re(num):
#     r = ""
#     for i in range(len(num)-1,-1,-1):
#         r +=num[i]
#     print(r)
        
# re("shubham")


# l = []

# pin = 999
# while True:
#     p = int(input("enter pin -"))
#     if p == pin :
#         break
#     else:
#         print("invalid pin")


# a = int(input("enter amount -"))
# l.append(a)






# def deposit():
#     amount = int(input("enter amount --"))
#     l.append(amount)
#     print(l)


# def withdrawl():
#     w = int(input("enter withdrawl amount -"))
#     balance = sum(l)
#     if w <=sum(l):
#         l.append(-w)
#     else:
#         print("insufficient balance ")

# def show():
#     print(sum(l))
    
# def pincode():
#     global pin 
#     old = int(input("enter old pin -"))
#     if old == pin:
#         new = int(input("enter a new pin --"))
#         pin = new
#         print("pin change sucessfully")
    
#     else:
#         print("wrong pin ")


# while True:
#     print("1 deposit")
#     print("2 withdrawl")
#     print("3 show balance")
#     print("4 show transaction")
#     print("5 pin change")
#     print("6 exit ")
#     c = input("enter -")
#     if c == "1":
#         deposit()
#     elif c == "2":
#         withdrawl()
#     elif c == "3":
#         show()

#     elif c == "4":
#         print(l)

#     elif c == "5":
#         pincode()


#     elif c == "6":
#         break


marks = []

def enter_marks():
    for i in range(5):
     a = int(input(f"enter marks of subject {i+1} :"))
     marks.append(a)
     print(marks)
    
enter_marks()


def total_marks():
   total = sum(marks)
   print(total)

total_marks()

def per_calculate():
   total = sum(marks)
   per = total / len(marks)
   print("percentage = ",round(per,2))


per_calculate()


def check_division():
   total = sum(marks)
   per = total / len(marks)
   if per >= 60:
      print("1st division")
   elif per >= 45:
      print("2nd division")
   elif per >= 33:
      print("3rd division")
   else:
      print("fail")

check_division()



