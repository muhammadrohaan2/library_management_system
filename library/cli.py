
from library import services, utils, repository 
  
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
                    utils.write_log("Application exited")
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
                utils.write_log(f"Menu option {choice} failed: {error}")
                print(f"Something went wrong: {error}")
                continue
        # print menu, read choice, dispatch to the right handler 
        ... 
  

def handle_add():    

    title=input("Enter title of book: ")
    author=input("Enter author of book: ")
    year=(input("Enter year of book: "))
    new_book={
        'id':repository.next_id(),
        'title':title,
        'author':author,
        'year':year,
        'available':True
    }
    errors=services.validate_book(new_book)
    if errors:
        print("\nErrors in Information of new Book\n")
        for e in errors:
            print('-',e)
        return
    
    new_book['year']=int(new_book['year'])
    repository.add_book(new_book)
    print("New Book Added Successfully")
 

def handle_list():
    books = repository.get_all_books()
    input("Press Enter to view all books: ")
    for book in books:
        print(book)

def handle_search():
    title = input("Enter book title to search: ").strip()
    books = services.search_books(title)
    for book in books:
        print(book)

def handle_update():
    id = input("Enter book ID to update: ")
    for book in repository.get_all_books():
        if book['id'] == id:
            book['title'] = input("Enter new title: ")
            book['author'] = input("Enter new author: ")
            book['year'] = input("Enter new year: ")
            print("Book updated successfully!")

def handle_borrow_return():
    services.search_books = input("Enter book ID: ")
    for book in repository.get_all_books():
          if book['id'] == services.search_books:

            if book['available']:
                print("Book borrowed!")

            else:
                print("Book returned!")

def handle_delete():
      repository.delete_book = input("Enter book ID: ")
for book in repository.get_all_books():
        if book['id'] == repository.delete_book:
            repository.get_all_books().remove(book)
            print("Book deleted successfully.")