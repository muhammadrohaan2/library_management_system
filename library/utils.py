from dbm import error


def write_log(message: str) -> None: 
    """Append a timestamped line to app.log.""" 
    ...  # reuse your Chapter 8 pattern 
    import os

    directory = os.path.dirname(LOG_FILE)
    if directory:
        os.makedirs(directory, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {message}\\n")





def prompt_int(message: str) -> int: 
    """Ask until the user types a valid integer.""" 
    ... 
    while True:
        try:
            return int(input(message).strip())
        except ValueError:
            print("Please enter a whole number.")


def format_book(book: dict) -> str: 
    """Return a single, aligned display row for a book.""" 
    ... 
    status = "Available" if book["available"] else "Borrowed"
    return (
            f"{book['id']:<5} {book['title'][:28]:<30} "
            f"{book['author'][:22]:<24} {book['year']:<6} {status}"
        )
    