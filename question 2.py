# Q2: Immutable borrower record using a tuple
def is_valid_date(s):
    if len(s) != 10 or s[4] != "-" or s[7] != "-":
        return False
    y, m, d = s[:4], s[5:7], s[8:10]
    if not (y.isdigit() and m.isdigit() and d.isdigit()):
        return False
    yr, mo, dy = int(y), int(m), int(d)
    feb = 29 if (yr % 4 == 0 and yr % 100 != 0) or yr % 400 == 0 else 28
    days = (31, feb, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
    return 1 <= mo <= 12 and 1 <= dy <= days[mo - 1]

def validate_borrower(rec):
    if not isinstance(rec, tuple) or len(rec) != 3:
        raise ValueError("Expected 3-field tuple.")
    name, lib_id, join_date = rec
    if not name.strip() or not (lib_id.startswith("B") and lib_id[1:].isdigit()):
        raise ValueError("Invalid name or ID.")
    if not is_valid_date(join_date):
        raise ValueError("Invalid YYYY-MM-DD date.")

def main():
    borrower = ("John Doe", "B1023", "2025-10-15")
    labels = ("Name", "Library ID", "Membership Date")
    try:
        validate_borrower(borrower)
    except ValueError as err:
        print(f"Validation error: {err}")
        return
    try:
        borrower[0] = "Jane Doe"
    except TypeError as err:
        print(f"Blocked (TypeError): {err}")
    updated = ("Jane Doe",) + borrower[1:]
    print("Updated copy:", updated)
    print(f"Original Borrower ({len(borrower)} fields):")
    for i in range(len(borrower)):
        print(f"  {labels[i]}: {borrower[i]}")

main()
