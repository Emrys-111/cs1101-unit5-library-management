# Q3: Tuple packing and unpacking for book metadata
def pack_book(title, author, year):
    t, a = " ".join(title.strip().split()), " ".join(author.strip().split())
    if not t or not a or not isinstance(year, int) or isinstance(year, bool) or not (1000 <= year <= 2026):
        raise ValueError("Invalid book metadata.")
    return (t, a, year)

def format_book(record):
    title, author, year = record
    return f"Title: {title}\nAuthor: {author}\nPublication Year: {year}"

def main():
    try:
        book_info = pack_book("The Alchemist", "Paulo Coelho", 1988)
        print("Packed book_info:", book_info)
        print(format_book(book_info))
        catalog = [book_info, pack_book("1984", "George Orwell", 1949)]
        unit = "book" if len(catalog) == 1 else "books"
        print(f"Catalog ({len(catalog)} {unit}):")
        for i, (t, a, y) in enumerate(catalog, 1):
            print(f"  {i}. {t} by {a} ({y})")
    except ValueError as err:
        print(f"Validation error: {err}")

main()
