# Python Mathematical Expression Calculator 🧮

## 📌 About the Project

This project consists of developing a Python calculator capable of recognizing and evaluating mathematical expressions containing two operands and one arithmetic operator.

Unlike a basic calculator, this program analyzes the expression step by step before performing the calculation.

## ✨ Features

- Supports addition (`+`), subtraction (`-`), multiplication (`*`) and division (`/`).
- Recognizes integer and decimal numbers.
- Accepts both `.` and `,` as decimal separators.
- Handles nested parentheses and operations.
- Detects syntax errors and semantic errors.
- Prevents division by zero.

## ⚙️ Concepts and Techniques

Through this project, I practiced:

- Functions and modular programming.
- String manipulation.
- Conditions and loops.
- Tuples and Boolean values.
- Recursion.
- Syntax and semantic error handling.

## 🧠 How Does It Work?

The program analyzes the mathematical expression progressively:

1. Recognizes the opening parenthesis.
2. Identifies the first operand.
3. Recognizes the arithmetic operator.
4. Identifies the second operand.
5. Checks the closing parenthesis.
6. Performs the calculation if the expression is valid.

**Recursion** is used to handle nested operations.

## 🧪 Examples and Tests

| Expression | Expected result |
|---|---|
| `(3+4)` | 7.0 |
| `(3.5+4)` | 7.5 |
| `((3+4)*2)` | 14.0 |
| `((3+4)/0)` | Semantic error |
| `(3+)` | Syntax error |
| `3+4` | Syntax error |

## ▶️ How to Run

1. Make sure Python is installed.
2. Clone or download this repository.
3. Open the project folder.
4. Run the Python file:

```bash
python calculatrice.py
```

*Replace `calculatrice.py` with the actual name of your Python file if different.*

## 📚 What I Learned

This project helped me understand how a mathematical expression can be analyzed and evaluated using programming logic.

It was also an opportunity to discover the importance of recursion, modularity and error handling while solving a practical problem.

---

*Developed as part of my Python learning journey.*
