from library.config import DATA_FILE 
  
def read_all_lines() -> list[str]: 
    """Return every non-empty line from the data file.""" 
    with open(DATA_FILE, "r") as file:
        books = []
        for line in file.read().splitlines():
            if line.strip():
                books.append(line)
        return books
  
def write_all_lines(lines: list[str]) -> None: 
    """Overwrite the data file with these lines.""" 
    ...  # TODO: open in "w" mode, write each line + "\n" 
    import os

    directory = os.path.dirname(DATA_FILE)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line.rstrip("\\n") + "\\n")
            
def append_line(line: str) -> None: 
    """Add one line to the end of the data file.""" 
    ...  # TODO: open in "a" mode 
    import os
    
    directory = os.path.dirname(DATA_FILE)
    if directory:
            os.makedirs(directory, exist_ok=True)
    with open(DATA_FILE, "a", encoding="utf-8") as file:
            file.write(line.rstrip("\\n") + "\\n")
    