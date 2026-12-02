from library.config import DELIMITER 
  
def parse_line(line: str) -> dict: 
    """Transform one raw file line into a book dict.""" 
    parts = line.strip().split(DELIMITER) 
    return { 
        "id": int(parts[0]), 
        "title": parts[1], 
        "author": parts[2], 
        "year": int(parts[3]), 
        "available": parts[4] == "True", 
    } 
  
def to_line(book: dict) -> str: 
    """Transform a book dict back into a file line (no newline).""" 
    return DELIMITER.join([ 
        str(book["id"]), 
        book["title"], 
        book["author"], 
        str(book["year"]), 
        str(book["available"]), 
    ])