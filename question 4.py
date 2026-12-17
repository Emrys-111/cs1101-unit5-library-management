# Q4: Indexing and slicing weekly borrowing statistics
def summarize_slice(records):
    if not records:
        raise ValueError("Empty borrowing slice.")
    total = sum(records)
    return total, total / len(records), max(records), min(records)

def format_weekly_counts(records):
    return "\n".join(
        f"  Week {w}: {c} {'book' if c == 1 else 'books'}"
        for w, c in enumerate(records, 1)
    )

def main():
    borrowed_books = [23, 19, 31, 27, 22, 30, 25]
    try:
        if not borrowed_books or not all(isinstance(n, int) and not isinstance(n, bool) and n >= 0 for n in borrowed_books):
            raise ValueError("Non-negative integer counts required.")
        weeks_2_to_5 = borrowed_books[1:5]
        borrowed_books[0] = 20
        total, avg, peak, low = summarize_slice(weeks_2_to_5)
        print("Updated list:", borrowed_books)
        print(format_weekly_counts(borrowed_books))
        print("Weeks 2 to 5 slice:", weeks_2_to_5)
        print(f"Summary: Total={total}, Avg={avg:.1f}/wk, Peak={peak}, Low={low}")
    except (IndexError, TypeError, ValueError) as err:
        print(f"Data error: {err}")

main()
