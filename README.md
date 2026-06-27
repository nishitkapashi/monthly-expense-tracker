
📊 Monthly Expense Tracker

A simple command-line Monthly Expense Tracker built with Python. This application allows users to record daily expenses, save them locally in a JSON file, view monthly expense summaries, and clear all stored data.

✨ Features
➕ Add new expenses
📅 Automatically records the current date
💾 Save expenses permanently using a JSON file
📂 Load previously saved expenses on startup
📊 View expenses grouped by month
💰 Calculate the total expenses for a selected month
🗑️ Clear all saved expense data
✅ Simple and beginner-friendly command-line interface
🛠️ Technologies Used
Python 3
JSON
datetime module
📁 Project Structure
Monthly-Expense-Tracker/
│
├── expense_tracker.py      # Main application
├── expenses.json           # Stores expense records
└── README.md               # Project documentation

🚀 Getting Started
Prerequisites
Python 3.x installed on your system
Clone the Repository
git clone https://github.com/your-username/monthly-expense-tracker.git
cd monthly-expense-tracker

Run the Application
python expense_tracker.py

📋 Menu
Monthly Expense Tracker

1. Add Expense
2. View Monthly Expenses
3. Clear Data
4. Exit

💡 Example
Add an Expense
Enter amount spend: 250
Enter category: Food

Expense added

View Monthly Expenses
Enter the month (YYYY-MM): 2026-06

Expenses for 2026-06

Category: Food
Amount: 250.0
Date: 2026-06-27

Total expense for 2026-06 : 250.0

📂 Data Storage

All expense records are stored in the expenses.json file.

Example:

[
    {
        "amount": 250.0,
        "category": "Food",
        "date": "2026-06-27"
    },
    {
        "amount": 500.0,
        "category": "Transport",
        "date": "2026-06-28"
    }
]

📈 Future Improvements
Edit existing expenses
Delete a single expense
Expense categories with statistics
Data visualization using Matplotlib
Monthly expense charts
Export data to CSV or Excel
Search expenses by category
Budget planning and alerts
Password protection
Graphical User Interface (GUI)
🤝 Contributing

Contributions, suggestions, and bug reports are welcome.

Fork the repository.
Create a new feature branch.
Commit your changes.
Open a Pull Request.
📜 License

This project is open source and available under the MIT License.

👨‍💻 Author

Developed as a Python practice project to learn:

Functions
Lists and Dictionaries
File Handling
JSON
Exception Handling
Loops and Conditional Statements
Modular Programming

If you found this project useful, consider giving it a ⭐ on GitHub.