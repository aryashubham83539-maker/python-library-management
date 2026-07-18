# for i in range(1,11):
#     print(i)

# n = int(input("enter the number here --"))

# for i in range(n,0,-1):
#     print(i)

"""sum q"""

# a = int(input("enter the num=="))
# sum = 0
# for i in range(1,a+1):
#     sum += i
#     print(sum)



# b = int(input("enter the num ="))
# even = 0
# odd = 0

# for i in range(1, b+1):
#     if i % 2 == 0:
#         even += i
#     else:
#         odd += i

# print("even sum", even)
# print("odd sum", odd)


# """counting question"""

# n = int(input("enter the number ="))
# count_even = 0
# count_odd = 0
# for i in range(1,n+1):
#     if i % 2 ==0:
#         count_even += 1
#     else:
#         count_odd += 1

# print("total even count",count_even)
# print("total odd count",count_odd)




v = 100
divisible_sum = 0
count = 0
for i in range(1,v+1):
    if i % 5==0:  # jitni baar conditrue hogi
        divisible_sum += i
        count += 1   # isma add hote rahegi 1 ,2 ,3,more....
                      # bas count karta hai jab true hogi
print("Sum ",divisible_sum)
print("Count",count)



# z = 12
# for i in range(1,z+1):
#     if z % i ==0:
#         print(i)


# t = int(input("enter the table which you want--"))

# for i in range(t,11):
#     print(f"{t}*{i}={t*i}")

"""prime number"""


# o = int(input("check the prime num--"))
# count = 0
# for i in range(1,o+1):
#     if o % i ==0:
#         count += 1  
# print(count)


# if count == 2:
#     print("this is prime number ==",i)
# else:
#     print("this is not prime number == ",i)


"""perfect number"""

# num = int(input("check your number or not --"))
# sum =0
# for i in range(1,num):
#     if num % i == 0:
#         sum += i
        

# if num == sum :
#     print("this is perfect number", num)
# else:
#     print("this is not perfect number -",num)



# x = int(input("enter the number ;;"))
# sum = 0
# count = 0
# for i in range(1,x+1):
#     if x %  i== 0:
#         sum += i
#         count += 1
#         print(i)

# print(sum)


# n = int(input("enter the number --"))

# for i in range(1,n+1):
#      print(f"{n}*{n} ={n*n}")




# """string value reverse in loop"""
# a = input("check your string pallindrome or not --")
# b = ""

# for i in range(len(a)-1,-1,-1):
#     b += a[i]

# print(b)

# if a == b:
#     print("your string is pallindrome -")
# else:
#     print("your string is not pallindrome")


# m = "from"
# o = ""
# for i in range(len(m)-1,-1,-1):
#     o+= m[i]

# print(o)


# a = "ghslhd2342&^%&^$&^$"
# alpha = 0
# dig = 0
# spchr = 0
# for i in a:
#     if i.isdigit():
#         dig += 1
#     elif i.isalpha():
#         alpha+=1
#     else:
#         spchr +=1

    
# print(f"1:-your digit {dig}\n2:-your alphabets {alpha}\n3:-your spchr {spchr}")

# """for string"""

# n =  input("check you char pallindrome or not ? --")
# var = ""

# for i in range(len(n)-1,-1,-1):
#     var += n[i]


# print(var)
# if var == n:
#     print("this is pallindrome character--", n)
# else:
#     print("this is not pallindrome character")



#     """for digit"""

# n =  int(input("check you char pallindrome or not ? --"))
# var = ""

# for i in range(len(n)-1,-1,-1):
#     var += n[i]


# print(var)
# if var == n:
#     print("this is pallindrome number--", n)
# else:
#     print("this is not pallindrome  number ")


n = 10
i = 0
while i < n: # 10
    i += 1
    if i % 2==0:
        print(i)
    else:
        print(i)