print("Library Management System")
from Add import Add_book
from Display import display_books
from Issue import issue_book
from Return import return_book

while True:
    print("1.Add Book")
    print("2.Display book")
    print("3.Issue Book")
    print("4.Return Book")
    print("5.Exit")
    choice = input("Enter your Choice:")
    if choice == "1" or choice == "Add Book":
        Add_book()
    elif choice == "2" or choice == "Display Book":
        display_books()
    elif choice == "3" or choice == "Issue Book":
         issue_book()
    elif choice == "4" or choice == "Return Book":
         return_book()
    elif  choice == "5" or choice == "Exit":
      break
