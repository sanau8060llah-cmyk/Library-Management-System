from Lib import library
def Add_book():
    book_name = input("Enter Book Name: ")
    author_name = input("Enter Author Name: ")

    book = {
        "Name": book_name,
        "Author": author_name,
        }

    library.append(book)   
    
    print(" Book Added Successfully!")

Add_book()

print("Library Data:")
print(library)

