# Task 7: Password Strength Checker & Generator

## 1. Overview and Objective

A menu-driven command-line security utility (titled **Password Security Tool** in the program output) that lets users evaluate the strength of an existing password or generate a new password using chosen character types. The objective is to practice character-class inspection, scoring logic, generator expressions, functions, and the `random` and `string` standard library modules.

## 2. Features and Functionality

- **Check Password Strength (`check_password`):** Evaluates a password against 6 criteria, assigns a score out of 6, and classifies it as `Weak`, `Medium`, or `Strong`.
- **Generate Secure Password (`generate_password`):** Creates a random password of a specified length (minimum `4`) using any combination of:
  1. Uppercase letters (`string.ascii_uppercase`)
  2. Lowercase letters (`string.ascii_lowercase`)
  3. Numbers (`string.digits`)
  4. Special symbols (`string.punctuation`)
- **Exit:** Closes the program cleanly.

## 3. Concepts and Python Topics Demonstrated

- Standard library modules: `random` (`random.choice`) and `string` character constants
- Character checks with `.isupper()`, `.islower()`, `.isdigit()`, and membership in `string.punctuation`
- Generator expressions with `any()` and `''.join()`
- Multi-branch scoring and rating conditionals (`if / elif / else`)
- Input validation for minimum length and empty character sets
- Menu-driven `while True` loop

## 4. Technologies Used

- Python 3
- Standard library: `random`, `string`

## 5. Project Structure

```text
Task7/
├── Task7.py
└── README.md
```

## 6. How the Program Works

### Password Strength Scoring (`check_password`)

The password receives 1 point for each criterion met (maximum score `6`):

| Criterion | Condition | Points |
| :--- | :--- | :---: |
| Minimum length | `len(password) >= 8` | +1 |
| Extended length | `len(password) >= 12` | +1 |
| Uppercase letter | Contains at least one `char.isupper()` | +1 |
| Lowercase letter | Contains at least one `char.islower()` | +1 |
| Digit | Contains at least one `char.isdigit()` | +1 |
| Special symbol | Contains at least one character in `string.punctuation` | +1 |

Final rating thresholds:

| Score | Rating |
| :---: | :--- |
| `0` – `2` | `Weak` |
| `3` – `4` | `Medium` |
| `5` – `6` | `Strong` |

### Password Generation (`generate_password`)

1. Prompts for an integer length; if `length < 4`, displays an error and returns to the menu.
2. Prompts for character-type choices (for example, `1234` enables all four sets).
3. Builds a combined `characters` string for each selected digit (`"1"`–`"4"`). If none are selected, displays an error and returns.
4. Generates the password using `''.join(random.choice(characters) for i in range(length))` and prints it.

## 7. Instructions to Run the Program

Python is an interpreted language, so no separate compilation step is required. From the repository root:

```bash
cd Task7
python Task7.py
```

*(On systems where Python 3 is mapped to `python3`, run `python3 Task7.py`.)*

## 8. Sample Input and Output

```text
===== PASSWORD SECURITY TOOL =====
1. Check Password Strength
2. Generate Secure Password
3. Exit

Enter your choice (1-3): 1
Enter your password: Hello@123456

===== PASSWORD STRENGTH =====
Password Length: 12
Strength Score: 6 / 6
Strength: Strong

Enter your choice (1-3): 2

===== PASSWORD GENERATOR =====
Enter password length: 12

Choose character types:
1. Include uppercase letters
2. Include lowercase letters
3. Include numbers
4. Include special symbols
Enter choices (example: 1234): 1234

Generated Password: k9!Qm2#XpL7@

Enter your choice (1-3): 3
Thank you for using Password Security Tool!
```

*(Generated passwords are random and will differ on each run.)*

## 9. Important Implementation Details

- **PRNG vs. CSPRNG:** The generator uses `random.choice()`, which is suitable for learning exercises but is not cryptographically secure. Production security tools should use Python's `secrets` module instead.
- **No guaranteed category inclusion:** Characters are sampled independently from the combined pool, so a generated password might occasionally omit one of the selected character categories—especially at shorter lengths.
- **Choice parsing:** The script checks membership for `"1"`, `"2"`, `"3"`, and `"4"` individually (`if "1" in choices:`); any other characters entered in the choices string are silently ignored.
- **Non-numeric length input:** Entering a non-integer for password length raises a `ValueError` because `int()` is not wrapped in `try / except`.
- **Visible password input:** Passwords typed into option `1` are echoed in plain text because `input()` is used rather than `getpass`.
