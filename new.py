


# n = int(input('check the number -')) # 10
# i = 1# start
# while i <= n:
#     if i % 2==0:
#         print(i,"even")
#     else:
#        print(i,"odd")
#     i += 1


# n = int(input("check the prime number --")) # 6
# count = 0
# i = 1
# while i <= n:
#     if n % i == 0:
#         print(i)
#         count += 1
#     i += 1
# if count == 2:
#     print("this is prime number" ,n)
# else:
#     print("this is not prime number",n)

# n = int(input("check the perfect number or not --"))
# copy = n
# sum = 0
# i = 1
# while i < n: # 6
#     if n % i ==0:
#         print(i)
#         sum += i
#     i += 1
# if sum == n:
#     print("this perfect number",sum)
# else:
#     print("this is not perfect number",sum)




# i = 1
# while i <=10:
#     if i % 2 == 0:
#         print(i, "Even")
#     else:
#         print(i, "Odd")
#     i += 1

# n = int(input("check the total sum of odd or even --"))
# sum_e = 0
# sum_o = 0
# i = 1
# while i <=n:
#     if i % 2==0:
#         print(i,"even")
#         sum_e += i
#     else:
#         print(i,"odd")
#         sum_o+= i
#     i += 1
# print(f"total sum of even {sum_e}")
# print(f"total sum of odd {sum_o}")




# a = 245
# i = 0
# rev = 0
# while i <=a:
#     rev = rev * 10 + a % 10
#     a = a // 10
#     i += 1
# print(rev)



b = "hello"
re = ""
for i in range(len(b)-1,-1,-1):
    re += b[i]
print(re)



l = [1,2,3,2,1,3,2,4,4]
n = []
for i in l:
    if i.count(i) > 1:
        n.append