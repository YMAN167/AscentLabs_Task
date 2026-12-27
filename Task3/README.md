# Task 3: Tip & Split Calculator

## 1. Overview and Objective

A command-line utility that calculates a tip based on a percentage of a bill and splits the final total equally among a group of people. The objective is to practice writing reusable, focused functions, performing arithmetic calculations, validating numeric inputs, and formatting currency output.

## 2. Features and Functionality

- Accepts the original bill amount, tip percentage, and number of people.
- Validates that the bill and tip percentage are non-negative and the number of people is positive.
- Computes the tip using `calculate_tip(bill, tip_percentage)`.
- Computes the per-person share using `split_bill(total_bill, people)`.
- Displays a formatted bill summary with amounts rounded to two decimal places in Indian Rupees (`₹`).

## 3. Concepts and Python Topics Demonstrated

- Function definition, parameters, and `return` values (`calculate_tip`, `split_bill`)
- Type conversion with `float()` and `int()`
- Arithmetic operations
- Input validation with compound logical conditions (`or`)
- Formatted strings (f-strings) with fixed-precision decimals (`:.2f`)

## 4. Technologies Used

- Python 3 (built-in features only; no external or standard-library imports)

## 5. Project Structure

```text
Task3/
├── Task3.py
└── README.md
```

## 6. How the Program Works

1. Two reusable helper functions are defined:
   - `calculate_tip(bill, tip_percentage)` returns `bill * tip_percentage / 100`.
   - `split_bill(total_bill, people)` returns `total_bill / people`.
2. The program prompts the user for `bill` (`float`), `tip_percentage` (`float`), and `people` (`int`).
3. It checks `if bill < 0 or tip_percentage < 0 or people <= 0:`. If true, it prints `"Invalid input! Please enter valid values."`.
4. Otherwise, it computes `tip`, `total_bill = bill + tip`, and `share`, then prints the itemized summary.

## 7. Instructions to Run the Program

Python is an interpreted language, so no separate compilation step is required. From the repository root:

```bash
cd Task3
python Task3.py
```

*(On systems where Python 3 is mapped to `python3`, run `python3 Task3.py`.)*

## 8. Sample Input and Output

**Valid input:**

```text
===== TIP & SPLIT CALCULATOR =====
Enter the total bill amount: ₹1200
Enter tip percentage: 10
Enter number of people: 4

===== BILL SUMMARY =====
Original Bill: ₹1200.00
Tip (10.0%): ₹120.00
Total Bill: ₹1320.00
Number of People: 4
Each Person Pays: ₹330.00

Thank you for using the calculator!
```

**Invalid input:**

```text
===== TIP & SPLIT CALCULATOR =====
Enter the total bill amount: ₹500
Enter tip percentage: 10
Enter number of people: 0
Invalid input! Please enter valid values.
```

## 9. Important Implementation Details

- **Single-run script:** The program performs one calculation per execution and exits (no loop).
- **Non-numeric input:** Entering non-numeric text raises a `ValueError` because `float()` and `int()` calls are not wrapped in `try / except`.
- **Boundary values:** A bill of `0` and a tip percentage of `0` are allowed; `people` must be at least `1` (preventing division by zero).
- **Currency symbol:** Prompts and output use the Unicode Rupee symbol (`₹`), so the terminal should support UTF-8 encoding to display it correctly.
- **No `__main__` guard:** Importing `Task3.py` as a module immediately runs the interactive prompts.
