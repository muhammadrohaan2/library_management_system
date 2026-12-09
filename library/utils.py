from library import repository 
  
def validate_book(book: dict) -> list[str]: 
    """Return a list of error messages (empty list means valid).""" 
    ...  # TODO: title non-empty, year is a sensible int, etc. 
  
def search_books(query: str) -> list[dict]: 
    """Case-insensitive match on title or author.""" 
    ...  # TODO: comprehension over repository.get_all_books() 
  
def sort_books(books: list[dict], key: str = "title") -> list[dict]: 
    """Return books sorted by the given field.""" 
    ...  # TODO: sorted(..., key=lambda b: b[key]) 
def format_book(book: dict) -> str: 
    """Return a single, aligned display row for a book.""" 
    ...  