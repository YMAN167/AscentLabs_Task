# Ascent Labs Internship Tasks

A collection of Python programming tasks completed during my internship at **Ascent Labs**. Each task is a self-contained command-line program designed to practice core Python fundamentals—ranging from control flow, lists, and dictionaries to modular functions, file persistence, API integration, and password evaluation.

## Overview of Tasks

| Task | Project Name | Description | Documentation |
| :---: | :--- | :--- | :--- |
| 1 | **Magic 8-Ball** | Interactive Q&A script that returns a randomly chosen answer from 8 predefined responses. | [View README](Task1/README.md) · [Code](Task1/Task1.py) |
| 2 | **Playlist Organizer** | Menu-driven playlist manager supporting view, add, remove, shuffle, sort, and longest-title lookup. | [View README](Task2/README.md) · [Code](Task2/Task2.py) |
| 3 | **Tip & Split Calculator** | Calculates a percentage tip and splits the total bill equally using reusable functions. | [View README](Task3/README.md) · [Code](Task3/Task3.py) |
| 4 | **Campus Slang Dictionary** | Menu-driven dictionary for case-insensitive slang lookup, adding new entries, and listing all terms. | [View README](Task4/README.md) · [Code](Task4/Task4.py) |
| 5 | **Digital Diary** | File-backed journal that saves date-stamped entries to `diary.txt`, displays all entries, and searches by keyword. | [View README](Task5/README.md) · [Code](Task5/Task5.py) |
| 6 | **Live Weather Check** | Fetches real-time weather data for any city using the Open-Meteo Geocoding and Forecast APIs. | [View README](Task6/README.md) · [Code](Task6/Task6.py) |
| 7 | **Password Strength Checker & Generator** | Scores passwords on a 0–6 scale (`Weak` / `Medium` / `Strong`) and generates random passwords from selected character sets. | [View README](Task7/README.md) · [Code](Task7/Task7.py) |

## Technologies and Concepts Covered

- **Language:** Python 3
- **Standard Library Modules:** `random`, `datetime`, `string`
- **Third-Party Library:** `requests` *(used only in [Task 6](Task6/README.md))*
- **External APIs:** Open-Meteo Geocoding API & Forecast API *(no API key required)*
- **Core Concepts:**
  - Loops (`while True`, `for`), conditionals (`if / elif / else`), and menu-driven CLI design
  - Data structures: lists and dictionaries
  - Reusable functions, parameters, and return values
  - String manipulation, case normalization, trimming, and f-string formatting
  - File I/O (`with open` in append/read modes) and date handling
  - Exception handling (`FileNotFoundError`, `RequestException`, `KeyError`, `IndexError`, `ValueError`)
  - HTTP requests, query parameters, and JSON parsing
  - Input validation and basic scoring logic

## Prerequisites

- **Python 3** installed and available in your terminal (`python` or `python3`).
- **`requests` package** *(required only for Task 6)*:
  ```bash
  pip install requests
  ```
- **Internet connection** *(required only for Task 6 to reach the Open-Meteo APIs)*.
- **UTF-8 terminal support** *(recommended so the `₹` symbol in Task 3 and `°C` symbol in Task 6 display cleanly)*.

## How to Run the Tasks

All tasks run directly from the terminal with no separate compilation step. Replace `<N>` with a task number from `1` to `7`:

```bash
cd Task<N>
python Task<N>.py
```

For example, to run **Task 5 (Digital Diary)**:

```bash
cd Task5
python Task5.py
```

*(If your system uses `python3`, run `python3 Task<N>.py` instead.)*

> **Note for Task 5:** Running option `1` creates `diary.txt` inside the current working directory. Running the script from inside `Task5/` keeps the diary file alongside the script.

## Repository Structure

```text
Ascent-Labs-Internship-Tasks/
├── README.md
├── Task1/
│   ├── README.md
│   └── Task1.py
├── Task2/
│   ├── README.md
│   └── Task2.py
├── Task3/
│   ├── README.md
│   └── Task3.py
├── Task4/
│   ├── README.md
│   └── Task4.py
├── Task5/
│   ├── README.md
│   └── Task5.py
├── Task6/
│   ├── README.md
│   └── Task6.py
└── Task7/
    ├── README.md
    └── Task7.py
```

## Acknowledgement

These tasks were completed as part of my Python programming internship at **Ascent Labs**. Thank you to the mentors and team at Ascent Labs for the guidance, structured assignments, and opportunity to strengthen my Python fundamentals through hands-on projects.
