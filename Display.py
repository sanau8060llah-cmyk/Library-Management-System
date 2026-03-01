from Lib import library

def display_books():
    if len(library) == 0:
        print("Library is empty.")
        exit

    for book in library:
        print(book)
display_books()