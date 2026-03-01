from Lib import library
def return_book():
    book_name = input("Enter Book Name to Return: ")

    for book in library:
        if book["Name"] == book_name:
            library.append(book)
            library.remove(book)
            print("Book Returned Successfully!")
        else:
            print("This book was not issued!")