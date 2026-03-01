from Lib import library

def issue_book():
    book_name = input("Enter Book Name: ")

    for book in library:
        if book["Name"] == book_name:
            print("Book is Available")
            print("Book Issued Successfully!")
        else:
            print("Book is Not Available")
