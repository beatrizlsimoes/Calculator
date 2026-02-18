# Calculator (Python GUI)

## Project Description

**Calculator** is a desktop graphical calculator developed in **Python** using the built-in **Tkinter** library.
The goal of this project is to provide a clean, simple, and user-friendly interface for performing everyday mathematical calculations without relying on the terminal.

This project is suitable for:

* Beginners learning **Python GUI development**
* Students practicing **event-driven programming**
* Anyone needing a lightweight desktop calculator

---

## Features

### Core Functionality

* Basic arithmetic operations:

  * Addition `+`
  * Subtraction `-`
  * Multiplication `*`
  * Division `/`
* Power operator using `^`
* Decimal number support
* Parentheses for complex expressions
* Real-time expression display

### User Interface

* Graphical window built with **Tkinter**
* Responsive button layout
* Clear and readable typography
* Dedicated **Clear (C)** button
* Result calculation using **=**

### Reliability & Safety

* Input validation
* Protection against:

  * Division by zero
  * Invalid expressions
  * Unexpected runtime errors
* Graceful **"Error"** message instead of crashes

---

## Technologies Used

* **Python 3**
* **Tkinter** (standard GUI library included with Python)

No external dependencies are required.

---

## Installation

### 1. Install Python

Download and install Python from the official website if not already installed.

Verify installation:

```bash
python --version
```

or

```bash
python3 --version
```

---

### 2. Clone or Download the Project

If using Git:

```bash
git clone <repository-url>
cd calculator
```

Or simply download the files manually.

---

## Running the Application

Navigate to the project folder in the terminal and run:

```bash
python calculator.py
```

or:

```bash
python3 calculator.py
```

After running the command, a **graphical calculator window** will appear.

---

## File Structure

```
calculator/
│
├── calculator.py   # Main application source code
└── README.md       # Project documentation
```

---

## How It Works

1. Button clicks insert characters into the display.
2. Pressing **=** evaluates the mathematical expression.
3. The result replaces the previous expression.
4. If evaluation fails, **"Error"** is shown.
5. Press **C** to reset the display.

Internally, the program:

* Uses **event-driven callbacks** for button actions
* Evaluates expressions dynamically
* Handles exceptions to prevent crashes

---

## Educational Value

This project demonstrates:

* GUI creation with **Tkinter**
* Layout management using **frames and buttons**
* Event handling in Python
* Basic **error handling** with `try/except`
* Structuring a small standalone Python application

It is ideal as a **first GUI project** in Python courses.

---

## Possible Future Improvements

### Functional Enhancements

* Scientific calculator functions:

  * `sin`, `cos`, `tan`
  * `log`, `ln`
  * Square root `√`
  * Constant `π`
* Calculation history panel
* Memory buttons (M+, M−, MR, MC)

### Interface Improvements

* Dark mode theme
* Keyboard input support
* Adjustable window size
* Modern styling with custom themes

### Technical Improvements

* Refactoring into **object-oriented design (OOP)**
* Unit tests for calculation logic
* Packaging as an executable application
* Cross-platform distribution

---

## Contributing

Contributions are welcome.

You may:

* Improve the interface
* Add scientific features
* Refactor the code
* Fix bugs or edge cases
* Write tests or documentation

Steps:

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Open a pull request

---

## License

This project is released for **educational and personal use**.
You are free to modify and distribute it for learning purposes.

