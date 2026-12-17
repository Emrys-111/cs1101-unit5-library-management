# Q1: Library book catalog using a list
def add_book(catalog, title):
    clean = " ".join(title.strip().split())
    if clean and not any(b.strip().lower() == clean.lower() for b in catalog):
        catalog.append(clean)

def remove_book(catalog, title):
    target = " ".join(title.strip().split()).lower()
    for book in catalog:
        if book.strip().lower() == target:
            catalog.remove(book)
            return book
    raise ValueError(f"Book not found: {title}")

def format_catalog(catalog):
    unit = "book" if len(catalog) == 1 else "books"
    lines = [f"Available Catalog ({len(catalog)} {unit}):"]
    lines += [f"  {i}. {t}" for i, t in enumerate(catalog, 1)]
    return "\n".join(lines)

def main():
    books = ["The Alchemist", "1984", "Moby Dick", "Pride and Prejudice"]
    print("Initial catalog:", books)
    add_book(books, "Harry Potter")
    add_book(books, "Percy Jackson")
    print("After adding:", books)
    try:
        print(f"Removed: {remove_book(books, '  moby dick ')}")
    except ValueError as err:
        print(err)
    books.sort(key=str.lower)
    print(format_catalog(books))
    print("Final sorted list:", books)

main()
