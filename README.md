# 💰 Smart Saving & Budget Planner 💰

The Smart Saving & Budget Planner is a Python-based financial planning application designed to help users understand their income, expenses, saving capacity, financial goals, and long-term wealth projection. The main objective is to encourage users to:

1. save consistently
2. spend within their means
3. create realistic saving goals
4. visualize the impact of disciplined saving over time

## The application follows the principle of

Save first, then spend what remains.

The project currently focuses on a command-line interface (CLI) foundation, with future improvements planned for GUI, data storage, charts, and intelligent financial recommendations.

My vision is to help people save, plan, and build wealth intentionally.

---

## 🚀 What This Project Does 🚀

The Smart Saving & Budget Planner supports a save-first budgeting flow by helping users:

- Capture and validate monthly income in flexible formats
- Enter all monthly expenses without a fixed limit
- Review total expenses and a concise monthly financial summary
- Recommend savings as 20% of income
- Calculate available cash after savings are reserved from income
- Define multiple saving goals and estimate how long each will take
- Project long-term savings over a user-defined multi-year horizon
- Project future wealth by calculating how much consistent monthly saving can accumulate over a selected period

---

## 🧩 Project Architecture 🧩

The application is built as a linear CLI workflow with clearly separated responsibilities:

- `income_collection.py` — collects and validates monthly income input, supporting commas and spaces for readability.
- `expense_collection.py` — gathers every expense entry until the user types `done`, then lists expenses and totals the expense amount.
- `expense_analysis.py` — imports income and expense data, calculates 20% recommended savings, computes available cash after savings, and determines final balance.
- `saving_goal_system.py` — imports the analysis results, collects saving goals, computes total goal amount, and estimates how many months are needed to reach the goals.
- `main.py` — imports `saving_goal_system`, prints income and projected annual savings, and offers a multi-year wealth projection prompt.

This structure keeps each module focused on one phase of the financial planning process.

> Note: There is no separate `wealth_projection.py` file in this repository. Wealth projection is handled inside `main.py` after the saving goal workflow completes.

---

## � Repository Structure 📁

```text
Smart Saving & Budget Planner/
├── main.py                 # CLI entry and annual wealth projection
├── income_collection.py    # income input & validation
├── expense_collection.py   # interactive expense entry and totals
├── expense_analysis.py     # savings recommendation & monthly report
├── saving_goal_system.py   # saving goals and time-to-target estimates
├── README.md               # project documentation
└── .gitignore              # Git ignore rules
```

- `main.py`: runs the final projection and prompts for multi-year estimates.
- `income_collection.py`: collects and sanitizes user income input.
- `expense_collection.py`: interactive expense entry and displays totals.
- `expense_analysis.py`: computes recommended savings and final balance.
- `saving_goal_system.py`: accepts goals and estimates months to reach them.

---

## 🛠️ Features 🛠️

### Income Collection

- Accepts monthly income entered with commas, spaces, or plain digits
- Cleans and validates input before converting to an integer
- Formats amounts in FCFA for clean display

### Expense Collection

- Accepts unlimited expense entries in one session
- Uses `done` to end expense entry mode
- Stores each expense as a name-and-amount pair
- Prints a detailed expense summary and total expense value

### Expense Analysis

- Computes total monthly expenses
- Recommends saving 20% of income first
- Calculates available cash after savings are reserved
- Computes final balance after expenses
- Displays guidance for positive, zero, or negative outcomes

### Saving Goals

- Supports entering multiple saving goals sequentially
- Calculates total saving goal amount
- Uses recommended monthly savings to estimate target completion time
- Rounds time upward to full months for realistic planning

### Wealth Projection

- Projects annual savings from the recommended monthly saving amount
- Estimates long-term accumulation over a chosen number of years
- Reinforces the impact of consistent saving habits

---

## ▶️ How to Run

1. Open a terminal inside this project folder.
2. Run:

```bash
python main.py
```

NOTE:  Follow the prompts to enter income, expenses, saving goals, and wealth projection details.

---

## 🔍 Current Limitations 🔍

This version is a command-line prototype focused on budgeting and savings planning:

- Text-based interface only; no graphical dashboard or web UI.
- All data is kept in memory during execution and is not persisted between runs.
- No user accounts, authentication, or profile management is provided.
- Input validation is simple and may not catch every invalid entry.---

## 🚧 Future Improvements 🚧

Possible next steps for this project:

- Save session data locally so users can review past budgets and progress.
- Allow users to edit income, expenses, and saving goals after entry.
- Add expense categories, recurring costs, and basic budgeting rules for better planning.
- Improve input validation and error handling for every user prompt.
- Add monthly summary reports and savings forecasts based on current cash flow.
- Add data export to CSV or JSON for offline review and backup.
- Add a terminal dashboard or optional GUI/web interface as the next user-facing upgrade.

---

## 🎯 Project Goal 🎯

This project aims to become a simple, reliable financial assistant that helps users build better saving habits and make more intentional decisions with their money.
Small, consistent actions today can create significant financial progress over time.

---

## 🧑‍💼 Author 🧑‍💼

Aletia Ebot

Aspiring ML, Python Engineer  &  Industrial Internet of Things (IIoT) |  Final year MSc. Telecommunications and Networks candidate
