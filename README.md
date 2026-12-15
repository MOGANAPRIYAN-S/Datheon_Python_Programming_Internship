# Python Programming Internship – Datheon

A collection of Python projects developed as part of the **Datheon Python Programming Internship**. This repository contains four practical projects demonstrating Python programming fundamentals, problem-solving, automation, data handling, and rule-based interaction.

## 📌 Internship Projects

### Task 1 – Hangman Word Guessing Game

**Description:**  
A simple interactive word-guessing game developed using Python. The program randomly selects a secret word, and the player attempts to guess it one letter at a time.

**Features:**
- Random word selection.
- Letter-by-letter guessing.
- Tracks previously guessed letters.
- Limited attempts.
- Displays game progress.
- Win and game-over conditions.

**Technologies:** Python, Random Module, Loops, Conditional Statements.

**File:** `hangman.py`

---

### Task 2 – Stock Portfolio Performance Tracker

**Description:**  
A Python-based portfolio tracking utility that calculates investment values and profit or loss for stock holdings using user-provided stock details.

**Features:**
- Accepts stock ticker symbols.
- Takes buying price and share quantity.
- Accepts current stock prices.
- Calculates total investment.
- Calculates current portfolio value.
- Computes profit or loss and percentage gain/loss.
- Exports portfolio summaries to a CSV file.

**Technologies:** Python, CSV Module, Dictionaries, File Handling.

**Files:** `portfolio.py`, `portfolio_summary.csv`

---

### Task 3 – Automated File Organizer & Cleanup Utility

**Description:**  
A desktop file management utility that automatically organizes files into categorized folders based on their file extensions.

**Features:**
- Scans files in a test directory.
- Identifies file extensions.
- Creates categorized folders automatically.
- Organizes documents, images, videos, archives, and code files.
- Moves files using Python file-handling libraries.
- Handles file movement errors.
- Displays an execution summary.

**Technologies:** Python, OS Module, Shutil Module, File Handling.

**File:** `organizer.py`

---

### Task 4 – Rule-Based Interactive Terminal Assistant / Chatbot

**Description:**  
An interactive terminal-based chatbot that identifies user queries using predefined keywords and regular expressions and responds using FAQ data stored in JSON format.

**Features:**
- Greeting recognition.
- Keyword-based response matching.
- JSON-based FAQ data loading.
- Regular expression-based input matching.
- Business hours and service-related responses.
- Handles unknown queries with fallback messages.
- Supports exit commands such as `bye`, `exit`, and `quit`.

**Technologies:** Python, JSON Module, Regular Expressions (`re`), Dictionaries.

**Files:** `chatbot.py`, `faqs.json`

---

## 📁 Repository Structure

```text
Datheon_Python_Programming_Internship/
│
├── Task-1-Hangman/
│   └── hangman.py
│
├── Task-2-Stock-Portfolio/
│   ├── portfolio.py
│   └── portfolio_summary.csv
│
├── Task-3-File-Organizer/
│   └── organizer.py
│
├── Task-4-Chatbot/
│   ├── chatbot.py
│   └── faqs.json
│
├── .gitignore
└── README.md
```

## ⚙️ Requirements

- Python 3.x
- Visual Studio Code or any Python-supported IDE
- Basic knowledge of running Python programs through a terminal.

No external Python packages are required for the core implementations.

## ▶️ How to Run the Projects

Open the respective project folder in the terminal and execute:

**Task 1 – Hangman**
```bash
py hangman.py
```

**Task 2 – Stock Portfolio Tracker**
```bash
py portfolio.py
```

**Task 3 – File Organizer**
```bash
py organizer.py
```

**Task 4 – Chatbot**
```bash
py chatbot.py
```

For Task 4, keep `chatbot.py` and `faqs.json` in the same folder.

## 🎯 Learning Outcomes

Through these projects, I gained practical experience in:

- Python programming and logical problem-solving.
- Functions, loops, conditional statements, and data structures.
- File handling and CSV data management.
- Directory operations and automation.
- JSON data processing.
- Regular expressions and keyword matching.
- Testing, debugging, and project organization.
- GitHub repository management.

## 👨‍💻 Author

**Mogana Priyan S**

AI & Data Science Student

GitHub: [MOGANAPRIYAN-S](https://github.com/MOGANAPRIYAN-S)

---

**Internship:** Datheon – Python Programming Internship

*Built with Python, practice, and continuous learning.*
