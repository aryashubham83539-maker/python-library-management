
# # while (condition)
# a = 1
# while a <= 10:
#     print(a)
#     a +=1 # updation

# a = 256 

# while a > 0:
#     print(a%10)  
#     a = a  // 10 

# %10 = last digit nikalta hai
# // 10 = last digit remove karta hai ye float value hata 
# tha

# a = 576
# rev = 0
# while a >0:
#     rev = rev * 10 + a % 10
#     a = a // 10

# print(rev)




# d = 344
# re = 0
# while d >0:
#     re = re *10 + d % 10
#     d = d // 10

# print(re)

# a = int(input("check the number p or not ="))
# copy = a
# reo = 0
# while a > 0:
#     reo = reo * 10 +a % 10
#     a = a // 10 # for a ko 0 karna the loop ko stop k liye
    
# print(reo)

# if copy == reo:
#     print("p", copy)
# else:
#     print("not p", copy)


# import random

# num= random.randint(1,10)

# tries = 0
# while True:
#     guess = int(input("please guess the number btw 1 to 10 :- "))
#     if num == guess:
#         tries +=1
#         print(f"you guessed the right number in {tries} - tries" )
#         break

#     elif num <guess:
#         print("go a little lower " )
#         tries += 1

#     elif num > guess:
#         print("go a little higher " )
#         tries +=1
        
#     else:
#         print("you guess wrong number  " )
#         tries += 1


# a = [1,2,-3,5,4,-5,-2]
# print("postive elements are ")
# for i in a:
#     if i > 0:
#         print(i)
# print("negative elements are ")
# for i in a:
#     if i <0:
#         print(i)

# b = [1,33,43,56,22,66,34,67]
# l = b[0]
# idx = 0
# for i in range(len(b)):
#     if b[i] > l:
#         l = b[i]
#         idx = i
# print(l,i)

# c = [2,44,22,56,33,4,3]
# l = c[0]
# s = c[0]
# for i in c:
#     if i > l:
#         s = l
#         l = i
# print(s)


# d = [1,34,32,56,3,55]
# l = d[0]
# s = d[0]
# third = d[0]

# for i in d:
#     if i > l:
#         s = l
#         l = i
#     elif s < i:
#         s = i
# print(l,s)


# a = [1,2,3,4,5]
# for i in range(len(a)-1):
#     if a[i] < a[i+1]:
#         continue
#     else:
#         print("this list is not sorted")
#         break
# else:
#     print("this list is sorted")



# a = [23,53,55,32,64,20,19]
# s = a[0]
# for i in a:
#     if i < s:
#         s = i
#     elif s < i:
#         s = i
# print(s)



# a = [1,2,3,4]
# for i in range(len(a)-1):
#     if a[i]  < a[i+1]:
#         continue
#     else:
#         print("not sorted")
#         break
# else:
#     print("sorted")

# marks = []
# for i in range(3):
#     m = input("enter marks here --")
#     marks.append(m)
# print(*marks)

# while True:


#     print("\n1 Add")
#     print("2 Show")
#     print("3 Average")
#     print("4 Exit")

    # choice = input("Enter choice: ")

    # if choice == "1":

    #     mark = int(input("Enter marks: "))

    #     marks.append(mark)

    # elif choice == "2":

    #     for i in marks:
    #         print(i)

    # elif choice == "3":

    #     total = 0

    #     for i in marks:
    #         total += i

    #     avg = total / len(marks)

    #     print("Average:", avg)

    # elif choice == "4":



l = [1,2,2,3,4,4,5]
c = []
count = 0
for i in l:
    if i not in c:
        c.append(i)
        count += 1

print(c)
print(count)

s = [1,2,3,4]
sq = []
for i in s:
    sq.append(i*i)

print(sq)
    

n = [1,2,3,4]
a = []
for i in range(len(n)-1):
   a.append(n[i] + n[i+1])

print(a)
    


# l1 = [1,2,3,4] 
# l2 = [3,4,5,6]

# common = []
# for i in l2:
#     if i in l1:
#         common.append(i)
# print(common)

# st =[]
# for i in range(2):
#     a = input("tell your name -")
#     b = int(input("enter your age -"))
#     st.append([a,b])

# print(st[0][1])

# l = [[1,2],[3,4],[5,6]]
# for i in l:
#     if i[0] % 2 ==0:
#         print(i[0])
#     elif i[1] % 2==0:
#         print(i[1])


# l1 =   [[10,2000],[9900,400],[7,834],[1000,23]]
# high = l1[0][0]
# for i in l1:
#     if i[0] > high:
#         high = i[0]

#     elif i [1] > high :
#         high = i[1]
# print(high)



# l1 =  [[10,2000],[99,400],[7,834],[1000,23]]
# high = i[0][0]
# for i in l1:
#     if i[0] > high:
#         high = i[0]

#     elif i [1] > high :
#         high = i[1]
# print(high)


# l = [[1,2],[3,4],[5,6]]

# sum = []
# for i in l:
#     sum.append(i[0]+i[1])
# for j in sum:
#     print(j)

# s = [[1,2],[3,4]]
# for i in s:
#     print(*i)

# l = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# sum = 0
# for i in range(len(l)):
#     sum += l[i][i]
# print(sum)


l = [1,2,3,2,4,1,5,6,9]

unique = [] 
dup = []
c = 0
for i in l:
    if i not in unique:
        c += 1
        unique.append(i)
    else:
        dup.append(i)

print("l = [1,2,3,2,4,1,5]")
print(f"unique elements are {unique}")
print(f"duplicates element {dup}")
print(f"total distinct elements {c}")


l1 = [
    [1,2,3],
    [4,5,6],
    [7,8,14]
]
s = 0
for i in range(len(l1)):
    s += l1[i][i]
print(s)

