from library import repository 
  
def validate_book(book: dict) -> list[str]: 
    """Return a list of error messages (empty list means valid).""" 
    ...  # TODO: title non-empty, year is a sensible int, etc. 
    errors = []
    title = str(book.get("title", "")).strip()
    author = str(book.get("author", "")).strip()
    year = book.get("year")

    if not title:
        errors.append("Title cannot be empty.")
    if not author:
        errors.append("Author cannot be empty.")
    if "|" in title or "|" in author:
        errors.append("Title and author cannot contain the pipe character.")
    if not isinstance(year, int) or not 0 < year <= 9999:
        errors.append("Year must be a valid positive year.")
    return errors

  
def search_books(query: str) -> list[dict]: 
    """Case-insensitive match on title or author.""" 
    ...  # TODO: comprehension over repository.get_all_books()  term = query.strip().lower()
    books = repository.get_all_books()
    results = []
    for book in books:
        if query.lower() in book["title"].lower() or query.lower() in book["author"].lower():
            results.append(book)
    return results


def sort_books(books: list[dict], key: str = "title") -> list[dict]: 
    """Return books sorted by the given field.""" 
    ...  # TODO: sorted(..., key=lambda b: b[key])
    key = input("Sort books by (id, title, author, year): ")
    if key not in ["id", "title", "author", "year"]:
        key = "title"
    books = sorted(books, key=lambda book: book[key])
    return books    