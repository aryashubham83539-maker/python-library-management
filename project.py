class Student_manage:
       
    def __init__(self,name,age):
        self.name = name
        self.age = age

students = []


while True:
    print("\n----- Student Management System -----")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    # add
    if choice == "1":

        a = input("enter name :")
        b = int(input("enter your age :"))
        obj = Student_manage(a,b)
        students.append(obj)
        print("student add sucessfully ......")

    elif choice =="2":
        if len(students) == 0:
               print("NO students found")
        else:
          for i in students:
            print(f"name:{i.name}\nage :{i.age}")

    elif choice == "3":
        s = input("enter student name :")
        found = False
        for i in students:
            if i.name.lower() ==  s.lower():
                print(f"name:{i.name}\nage:{i.age}")
                found = True
                break

        if not found:
                print("Student not found ")

    elif choice == "4":
        u = input("Enter student name to delete:")
        for i in students:
            if i.name.lower()  == u.lower():
                students.remove(i)
                print("Student deleted....")
            else:
                print("Student not found...")

    elif choice == "5":
        print("Program Closed")
        break





