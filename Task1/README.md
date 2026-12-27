# Task 1: Magic 8-Ball

## 1. Overview and Objective

A simple command-line Magic 8-Ball game written in Python. The user asks any question and receives a randomly selected response from a predefined list of eight classic-style answers. The objective of this task is to practice Python lists, user input handling, loops, conditionals, and the `random` standard library module.

## 2. Features and Functionality

- Interactive prompt loop where users can ask multiple questions in a single session.
- Selects a response at random from 8 predefined answers using `random.choice()`.
- Supports exiting the program at any time by typing `quit` (case-insensitive).

## 3. Concepts and Python Topics Demonstrated

- Importing and using standard library modules (`random`)
- Lists to store string responses
- Infinite `while True` loops and loop termination with `break`
- Conditional statements (`if`)
- String case normalization using `.lower()`
- Console input (`input()`) and formatted output (`print()`)

## 4. Technologies Used

- Python 3
- Standard library: `random`

## 5. Project Structure

```text
Task1/
├── Task1.py
└── README.md
```

## 6. How the Program Works

1. The script defines a list named `responses` containing eight possible answers.
2. It prints a welcome message and instructions for quitting.
3. Inside a `while True` loop, the program prompts the user for a question.
4. If `question.lower() == "quit"`, it prints a goodbye message and breaks out of the loop.
5. Otherwise, it picks one entry randomly via `random.choice(responses)` and displays it.

## 7. Instructions to Run the Program

Python is an interpreted language, so no separate compilation step is required. From the repository root:

```bash
cd Task1
python Task1.py
```

*(On systems where Python 3 is mapped to `python3`, run `python3 Task1.py`.)*

## 8. Sample Input and Output

```text
Welcome to the Magic 8-Ball!
Ask the universe a question.
Type 'quit' to exit.

Ask your question: Will I ace my Python exam?
Magic 8-Ball says: Yes, definitely!

Ask your question: Should I take a break?
Magic 8-Ball says: Ask again later.

Ask your question: quit
Goodbye! Thanks for playing!
```

*(Responses are chosen randomly, so actual answers will vary on each run.)*

## 9. Important Implementation Details

- **Predefined responses (8 total):** `"Yes, definitely!"`, `"Ask again later."`, `"No chance."`, `"It is certain!"`, `"Maybe!"`, `"Don't count on it."`, `"Absolutely yes!"`, and `"The future is unclear."`
- **Exit check:** Comparison uses `question.lower() == "quit"` without `.strip()`, so leading or trailing spaces (e.g., `"quit "`) are treated as a regular question rather than an exit command.
- **Empty input:** Pressing Enter without typing a question is not filtered out; the program still responds with a randomly chosen answer.
