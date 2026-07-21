# python-library-management




books = []
def add_book(): 
    book_id = int(input('enter book id :'))
    found = False
    for i in books:
        if i["book_id"] == book_id :
            found= True

    if found == True:
        print("book id  is  already exist ...`")
        return
    
    book ={
        "book_id" : book_id ,
        "name" : input("enter book name :").strip(),
        "author" : input("enter author name :").strip(),
        "status" : "Available"

    }
    books.append(book)
    print("✅ Book added successfully.")
        



def search_book():
    search = int(input("enter your book id :"))
    found = False
    for i in books:
        if i["book_id"] == search:
            print(f"ID : {i["book_id"]}")
            print(f"Name : {i["name"]}")
            print(f"Author: {i["author"]}")
            print(f"Status : {i["status"]}")
            print("======================")
            found = True
            break
    if found == False:
        print("book not found")





 


def show_all_books():
    if len(books) ==0:
        print("books not found")
    else:
        print("LIBRARY")
        for book in books:
            print(f"ID : {book["book_id"]}")
            print(f"Name : {book["name"]}")
            print(f"Author : {book["author"]}")
            print(f"Status : {book["status"]}")
            print("======================= \n\n")
          



def delete_book():
        c = input("if you really delete your book enter (y or n) :")
        if c == "y" or c == "Y":
          Book_id = int(input("enter your book id for deletion of your book :"))
          found = False
          for i in books:
            if i['book_id'] == Book_id :
                books.remove(i)
                print("Book delete sucessfully...")
                found = True
                break
          if found == False:
                print("book not found ")
    
def update_details():
    show_all_books()
    book_id = int(input("which book you update enter book id for update :"))
    found = False
    for i in books:
        if i['book_id']  == book_id :
            name = input("enter new name for your book :")
            author = input("enter new author name of your book :")
            i['name'] = name
            i['author'] = author
            print("update book information sucessfully..")
            found = True
            break
    if found == False:
        print("no such as book id found please try again ...:")


def issue_book():
    book_id = int(input("enter your book id for issue :"))
    found = False
    for i in books:
        if i["book_id"] == book_id:
            found = True

            if i["status"] == "Issued":
                print("book is already issued .")
            else:

               confirm = input("if you really issue of your book enter (y or n) :")
               if confirm == "y":
                   i["status"] = "Issued"
                   print("book issued sucessfully ..")
               else:
                   print("issue cancelled")

            break 

                 
    if found == False:
        print("book not found ..")


def return_book():
    book_id = int(input("enter your book id for return :"))
    found = False
    for i in books:
        if i["book_id"] == book_id:
            if i["status"] == "Available":
                print("book is already available")
            elif i["status"] == "Issued":
               i["status"] = "Available"
               print("book returned sucessfully..")
               found = True
               break
    if found == False:
        print("book not found..")












while True:
    print("==PYTHON LIBRRARY PROJECT==")
    print("1.Add Book")
    print("2.Show all Books")
    print("3.Search book")
    print("4.Delete book")
    print("5.Update book")
    print("6.Issue book")
    print("7.return book")
    print("8.Exit")


    c = input("enter your response :")
    if c == "1":
        add_book()
    elif c == "2":
        show_all_books()
    elif c =="3":
        search_book()
    elif c == "4":
        delete_book()
    elif c == "5":
        update_details()
    elif c == "6":
        issue_book()
    elif c == "7":
        return_book()
    elif c =="8":
        print("programe end ..")
        break

    else:
        print("invalid response")
        
            
