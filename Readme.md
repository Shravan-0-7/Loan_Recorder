Loan_Manager

A Python-based command-line tool for adding, saving, and displaying loan records using JSON storage.

Features
Loan Entry

Enter borrower name, loan amount, interest rate, and duration.

Input validation for numbers to avoid errors.

Data Storage

Automatically creates and updates loan.json.

Appends new loan entries without deleting previous ones.

Handles empty or corrupted JSON files safely.

Record Display

Prints all saved loan entries in a clean, formatted style.

Uses readable JSON formatting for clarity.

File Structure

loan.py – Main script
loan.json – Auto-generated data file
README.md – Documentation

Usage

Run the script using: python loan.py

Enter the loan details when prompted.

The program saves the record and displays all existing records.

Output Format

Displays borrower name, loan amount, interest rate, and duration in months in a clean readable format.

Notes

loan.json is created automatically if it does not exist.

Delete loan.json anytime to reset all stored loan data.