from xml.parsers.expat import errors

from library import services, repository, utils 
  
def run() -> None: 
    """Main menu loop — the only place that prints or reads input.""" 
    while True:  
        print("\n==== Library Management System ====")
        print("1. Add book")
        print("2. List all books")
        print("3. Search books")
        print("4. Update book")
        print("5. Borrow / Return book")
        print("6. Delete book")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        try: 
            if choice == "0":
                    print("Goodbye!")
                    write_log("Application exited")
                    break
            elif choice == "1":
                    handle_add()
            elif choice == "2":
                    handle_list()
            elif choice == "3":
                    handle_search()
            elif choice == "4":
                    handle_update()
            elif choice == "5":
                    handle_borrow_return() 
            elif choice == "6":
                    handle_delete()
            else:
                print("Invalid option. Try again.")
                continue
        except (OSError, ValueError) as error:
                write_log(f"Menu option {choice} failed: {error}")
                print(f"Something went wrong: {error}")
        # print menu, read choice, dispatch to the right handler 
        ... 
  
       
def handle_add() -> None:
    """Collect details and add a book through the service layer."""
    title = input("Book title: ").strip()
    author = input("Author: ").strip()
    year = prompt_int("Publication year: ")
    success, errors = services.create_book(title, author, year)
    if success:
        print("Book added successfully.")
    else:
        for error in errors:
            print(error)


def handle_add():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    year = int(input("Enter book year: "))
    if added: 
     print("Book Added Successfully!")
    else:
     print("Failed to add book, Try again.")
    

def handle_list() -> None:
    """List books, optionally sorted."""
    books = repository.get_all_books()
    choice = input("Sort by title, author, year or id? (Enter = title): ").strip().lower()
    print_books(services.sort_books(books, choice or "title"))


def handle_list():
    books = repository.get_all_books()
    input("Press Enter to view all books: ")
    for book in books:
        print(book)

def handle_search() -> None:
    """Search books by title or author."""
    query = input("Enter title or author to search: ").strip()
    print_books(services.search_books(query))

def handle_search():
    title = input("Enter book title to search: ")
    book = services.search_books(title)
    print(book)
