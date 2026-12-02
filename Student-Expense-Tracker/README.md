# 🎓 Student Expense Tracker

A Python project that helps students record everyday expenses, manage a monthly budget, and understand their spending habits.

This repository includes two implementations:
- **Streamlit web application** (`app.py`)
- **Command-line application** (`expense_tracker.py`)

## ✨ Features

### Streamlit web application
- User registration and login
- Individual user budgets and expense records
- Monthly budget, spending, and remaining-balance dashboard
- Add, edit, and delete expenses
- Expense categories: Food, Transport, Education, Entertainment, Shopping, Recharge, Hostel, and Other
- Monthly spending analytics and category-wise charts
- Export expense history as CSV
- Update monthly budget in Settings

### Command-line application
- Set a monthly budget
- Add and view expenses
- View remaining balance and budget usage
- See category-wise spending summaries
- Store local data in JSON

## 🧰 Technologies Used

- Python
- Streamlit
- Pandas
- JSON for local data storage
- Git and GitHub

## 📁 Project Structure

```text
Student-Expense-Tracker/
├── app.py
├── expense_tracker.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Student-Expense-Tracker.git
cd Student-Expense-Tracker
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Create and activate a virtual environment (recommended)

**Windows PowerShell:**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Streamlit web application

```bash
python -m streamlit run app.py
```

Streamlit will show a local URL in the terminal. Open that URL in your browser.

### 5. Run the command-line version

Open a separate terminal in the project folder and run:

```bash
python expense_tracker.py
```

## 💾 Data Storage

The applications use local JSON files for data:
- `users.json` is created by the Streamlit app to store registered accounts, budgets, and expenses.
- `expenses.json` is used by the command-line app to store its budget and expenses.

These files are created locally when the applications run. They are intentionally excluded from Git using `.gitignore` because they may contain private user information. Your data is stored on the machine running the application; this project does not currently provide cloud database synchronization.

## 🔐 Security Note

This is an educational portfolio project, not a production-ready financial service. The current Streamlit implementation uses SHA-256 password hashing without a password-specific salt. For a production deployment, use a dedicated password-hashing method such as Argon2id or bcrypt, add stronger input validation, and use a properly secured database and secrets management.

Do not commit real passwords, private account data, or personal expense records.

## 🎯 Learning Outcomes

This project demonstrates:
- Python functions, conditionals, loops, and data structures
- File handling and JSON data persistence
- Basic authentication and session state
- Building interactive applications with Streamlit
- Data processing with Pandas
- Data visualization and CSV export
- Version control with Git and GitHub

## 🔮 Future Improvements

- Database integration using SQLite or PostgreSQL
- Stronger authentication and password reset
- Downloadable monthly PDF reports
- Search and filter expenses
- Recurring expense tracking
- Deployment with persistent, secure storage

## 👨‍💻 Author

**YOUR NAME**

Computer Engineering Student

GitHub: https://github.com/YOUR-USERNAME

---

If you find this project useful, consider giving the repository a ⭐.
