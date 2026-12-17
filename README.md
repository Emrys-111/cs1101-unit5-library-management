# CS 1101 — Unit 5: Library Management Components

Python assignment modules for **CS 1101: Programming Fundamentals (Unit 5)** demonstrating lists, tuples, tuple packing/unpacking, and sequence indexing/slicing in a library management context.

## Files

| File | Topic | Summary |
| --- | --- | --- |
| `question 1.py` | Lists (Mutable Collections) | Manages a library book catalog with normalized duplicate-safe additions, case-insensitive removals with error handling, and alphabetical sorting. |
| `question 2.py` | Tuples (Immutable Collections) | Stores borrower records as validated 3-field tuples (including leap-year calendar date checks), demonstrates tuple immutability (`TypeError`), and builds an updated copy via concatenation. |
| `question 3.py` | Tuple Packing & Unpacking | Validates and packs book metadata `(title, author, year)` into tuples, unpacks fields for formatted display, and iterates over a catalog of tuples. |
| `question 4.py` | Indexing & Slicing | Tracks weekly book checkouts, slices Weeks 2–5 as a shallow copy, updates Week 1 via indexing without affecting the slice, and computes summary statistics (total, average, peak, low). |

## Requirements

- Python 3.8+

## Running the Scripts

```bash
python3 "question 1.py"
python3 "question 2.py"
python3 "question 3.py"
python3 "question 4.py"
```
