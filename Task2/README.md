# Task 2: Playlist Organizer

## 1. Overview and Objective

A menu-driven command-line application for managing a music playlist in Python. The program comes preloaded with five songs and lets users view, add, remove, shuffle, sort, and inspect song titles. The objective is to practice list operations, menu loops, and built-in functions alongside the `random` module.

## 2. Features and Functionality

- **View Playlist:** Displays every song currently in the list, or shows an empty-playlist message.
- **Add Song:** Appends a new song title to the playlist.
- **Remove Song:** Deletes a matching song title if it exists; otherwise informs the user it was not found.
- **Shuffle Playlist:** Randomly reorders the songs in place.
- **Sort Playlist:** Sorts the playlist alphabetically in place.
- **Find Longest Song Title:** Identifies the song with the maximum character length and displays both the title and its character count.
- **Exit:** Terminates the program cleanly.

## 3. Concepts and Python Topics Demonstrated

- List creation, membership checks (`in`), and mutation (`append()`, `remove()`, `sort()`)
- In-place randomization with `random.shuffle()`
- Higher-order usage of `max(playlist, key=len)` and `len()`
- Iteration with `for` loops
- Truthiness check for empty lists (`if playlist:`)
- Menu-driven control flow using `while True` and `if / elif / else`

## 4. Technologies Used

- Python 3
- Standard library: `random`

## 5. Project Structure

```text
Task2/
├── Task2.py
└── README.md
```

## 6. How the Program Works

1. The script initializes `playlist` with five default songs: `"Shape of You"`, `"Perfect"`, `"Believer"`, `"Let Her Go"`, and `"Counting Stars"`.
2. In an infinite loop, it prints the seven-option menu and reads the user's choice (`"1"`–`"7"`).
3. Based on the selected option, it runs the corresponding list operation and displays a status message.
4. Any input outside `"1"`–`"7"` prints `"Invalid choice! Please enter 1 to 7."`.
5. Selecting `"7"` prints a thank-you message and exits via `break`.

## 7. Instructions to Run the Program

Python is an interpreted language, so no separate compilation step is required. From the repository root:

```bash
cd Task2
python Task2.py
```

*(On systems where Python 3 is mapped to `python3`, run `python3 Task2.py`.)*

## 8. Sample Input and Output

```text
===== PLAYLIST ORGANIZER =====
1. View Playlist
2. Add Song
3. Remove Song
4. Shuffle Playlist
5. Sort Playlist
6. Find Longest Song Title
7. Exit

Enter your choice (1-7): 1

Your Playlist:
- Shape of You
- Perfect
- Believer
- Let Her Go
- Counting Stars

Enter your choice (1-7): 6
Longest song title: Counting Stars
Number of characters: 14

Enter your choice (1-7): 5
Playlist sorted alphabetically!

Enter your choice (1-7): 7
Thank you for using Playlist Organizer!
```

## 9. Important Implementation Details

- **In-memory storage:** Changes to the playlist last only for the current session and reset when the program restarts.
- **Case-sensitive removal:** `remove()` uses exact matching, so `"believer"` will not match `"Believer"`. If duplicate titles exist, only the first occurrence is removed.
- **Unvalidated additions:** Empty strings and duplicate song names are accepted when adding songs.
- **Sorting order:** `playlist.sort()` uses Python's default lexicographical (ASCII) ordering, where uppercase letters sort before lowercase letters.
- **In-place operations:** Options `4` (Shuffle) and `5` (Sort) reorder the list in place without printing it automatically; use option `1` to inspect the updated order.
- **Tie handling:** If two songs share the maximum length, `max()` returns the first one encountered.
