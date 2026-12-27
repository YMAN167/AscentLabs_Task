# Task 5: Digital Diary

## 1. Overview and Objective

A file-backed command-line journal application written in Python. Users can write daily diary entries stamped with the current date, view all saved entries, and search past entries by keyword. The objective is to practice persistent file I/O (append and read modes), working with dates via `datetime`, basic string parsing, and exception handling.

## 2. Features and Functionality

- **Write a new entry (`add_entry`):** Prompts for diary text, attaches the current system date (`YYYY-MM-DD`), and appends the entry to `diary.txt`.
- **View all entries (`view_entries`):** Reads and prints the entire contents of `diary.txt`, handling both an empty file and a missing file.
- **Search entries by keyword (`search_entries`):** Performs a case-insensitive keyword search across saved entry blocks and prints every matching entry.
- **Exit:** Closes the program cleanly.

## 3. Concepts and Python Topics Demonstrated

- Standard library date handling with `datetime.date.today()`
- File I/O with context managers (`with open(...) as file:`) in append (`"a"`) and read (`"r"`) modes
- Exception handling for missing files (`try / except FileNotFoundError`)
- String manipulation (`.lower()`, `.split()`, substring membership with `in`, string repetition `"-" * 40`)
- Modular design using functions (`add_entry`, `view_entries`, `search_entries`)
- Menu-driven `while True` loop

## 4. Technologies Used

- Python 3
- Standard library: `datetime`

## 5. Project Structure

```text
Task5/
├── Task5.py
└── README.md
```

*(Running option `1` creates `diary.txt` automatically in the current working directory.)*

## 6. How the Program Works

1. The script defines `FILE_NAME = "diary.txt"` as the storage file.
2. In a `while True` loop, it presents four options (`1`–`4`) and calls the corresponding function:
   - **`add_entry()`:** Gets `datetime.date.today()`, reads the entry text, and appends it to `diary.txt` with a date header and a 40-hyphen separator line.
   - **`view_entries()`:** Opens `diary.txt` in read mode and prints its contents if non-empty. Prints a friendly message if the file is empty or does not exist yet.
   - **`search_entries()`:** Prompts for a keyword, converts it to lowercase, reads `diary.txt`, checks whether the keyword appears in `entries.lower()`, splits entries on `"-" * 40`, and prints each matching block along with a separator line.
3. Selecting `"4"` prints a goodbye message and exits the loop.

### Storage File Format (`diary.txt`)

Each saved entry is appended using the following plain-text format:

```text

Date: YYYY-MM-DD
<user's diary entry text>
----------------------------------------
```

## 7. Instructions to Run the Program

Python is an interpreted language, so no separate compilation step is required. From the repository root:

```bash
cd Task5
python Task5.py
```

*(On systems where Python 3 is mapped to `python3`, run `python3 Task5.py`.)*

## 8. Sample Input and Output

```text
===== DIGITAL DIARY =====
1. Write a new entry
2. View all entries
3. Search entries by keyword
4. Exit

Enter your choice (1-4): 1

===== WRITE DIARY ENTRY =====
Write your diary entry: Finished my Python file handling task today!
Diary entry saved successfully!

Enter your choice (1-4): 3

Enter keyword to search: python

Matching entries found:


Date: 2026-12-27
Finished my Python file handling task today!

----------------------------------------

Enter your choice (1-4): 4
Thank you for using Digital Diary!
```

## 9. Important Implementation Details

- **No grading or marks logic:** Despite any general template references, `Task5.py` is strictly a Digital Diary application; it does not read CSV/mark files or perform mark validation, percentage calculations, or grading.
- **Working directory:** `FILE_NAME` is a relative path (`"diary.txt"`), so the file is created and read in whichever directory you launch the script from.
- **File encoding:** `open()` is called without an explicit `encoding` parameter, so Python uses the operating system's default encoding.
- **Delimiter limitation:** `search_entries()` splits entries on 40 consecutive hyphens (`"-" * 40`). An entry containing that exact string will be split across multiple blocks during search.
- **Search scope and empty keywords:** Search checks the entire entry block (including the `Date:` line). An empty keyword matches every block, including the empty trailing segment after the final separator.
- **No edit or delete:** The program supports creating, viewing, and searching entries only; existing entries cannot be edited or deleted through the menu.
