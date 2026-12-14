from library import services, repository, utils 
  
def run() -> None: 
    """Main menu loop — the only place that prints or reads input.""" 
    while True: 
        # print menu, read choice, dispatch to the right handler 
        ... 
  
def handle_add() -> None: 
    title = input("Book title: ").strip()
    author = input("Author: ").strip()
    year = prompt_int("Publication year: ")
def handle_list() -> None: 
    books = repository.get_all_books()
    choice = input("Sort by title, author, year or id? (Enter = title): ").strip().lower()
    print_books(services.sort_books(books, choice or "title"))

 
def handle_search() -> None: ... 
query = input("Enter title or author to search: ").strip()
print_books(services.search_books(query))

