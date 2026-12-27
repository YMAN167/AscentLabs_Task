# Task 4: Campus Slang Dictionary

## 1. Overview and Objective

A menu-driven Python dictionary application containing common campus and hostel slang terms along with their meanings. Users can search for existing terms, add new entries, or list the full dictionary. The objective is to practice Python dictionaries, key-value iteration, string trimming, and case-insensitive searching.

## 2. Features and Functionality

- **Search for a slang word:** Performs a case-insensitive lookup across dictionary keys and prints the meaning if found.
- **Add a new slang word:** Prompts for a word and its meaning, strips leading/trailing whitespace, rejects empty values, and saves the entry in the dictionary.
- **Display all slang words:** Prints every stored word and its meaning.
- **Exit:** Closes the program cleanly.

## 3. Concepts and Python Topics Demonstrated

- Dictionaries (key-value storage, indexing, insertion, and `.items()` iteration)
- Case-insensitive string comparison with `.lower()`
- Input sanitization with `.strip()`
- Boolean flag tracking (`found = False`) and loop control (`break`)
- Menu-driven `while True` loop with `if / elif / else`

## 4. Technologies Used

- Python 3 (built-in features only; no external or standard-library imports)

## 5. Project Structure

```text
Task4/
├── Task4.py
└── README.md
```

## 6. How the Program Works

1. The script initializes `slang_dictionary` with eight predefined campus terms: `Bro`, `Lit`, `Bunk`, `Fresher`, `Chill`, `Scene`, `Vibe`, and `Proxy`.
2. Inside a `while True` loop, it displays a four-option menu and reads the user's choice (`"1"`–`"4"`).
3. Option `1` iterates over dictionary keys comparing `slang.lower() == word.lower()`. If a match is found, it prints the meaning and stops searching; otherwise it reports `"Slang word not found!"`.
4. Option `2` strips whitespace from both inputs, checks `if word and meaning:`, and inserts `slang_dictionary[word] = meaning`. Empty inputs print an error message.
5. Option `3` prints every `word : meaning` pair using `slang_dictionary.items()`.
6. Option `4` exits the loop with a thank-you message.

## 7. Instructions to Run the Program

Python is an interpreted language, so no separate compilation step is required. From the repository root:

```bash
cd Task4
python Task4.py
```

*(On systems where Python 3 is mapped to `python3`, run `python3 Task4.py`.)*

## 8. Sample Input and Output

```text
===== CAMPUS SLANG DICTIONARY =====
1. Search for a slang word
2. Add a new slang word
3. Display all slang words
4. Exit

Enter your choice (1-4): 1
Enter slang word to search: bunk
Meaning: Skipping a class or lecture

Enter your choice (1-4): 2
Enter new slang word: Canteen
Enter its meaning: The campus hangout and food spot
New slang word added successfully!

Enter your choice (1-4): 4
Thank you for using Campus Slang Dictionary!
```

## 9. Important Implementation Details

- **In-memory storage:** Newly added words persist only while the program is running and are not saved to a file.
- **Search whitespace:** Search input is not stripped with `.strip()`, so leading or trailing spaces can prevent a match.
- **Duplicate/casing behavior on insert:** Adding a term with the exact same casing overwrites the existing meaning. Adding a term with different casing (e.g., `"bro"` when `"Bro"` already exists) creates a separate key, and case-insensitive search returns the first match encountered.
- **Default entries (8 total):** `Bro`, `Lit`, `Bunk`, `Fresher`, `Chill`, `Scene`, `Vibe`, and `Proxy`.
