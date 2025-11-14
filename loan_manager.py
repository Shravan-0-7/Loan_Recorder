import json
import os


class Loan:
    def __init__(self):
        self.borrower_name = ""
        self.amount = 0.0
        self.interest = 0.0
        self.duration = 0  # months

    def get_details(self):
        """Take user input and validate."""
        try:
            print("\n--- ENTER NEW LOAN DETAILS ---")
            self.borrower_name = input("Enter borrower name: ").strip()

            if not self.borrower_name:
                print("❌ Borrower name cannot be empty.")
                return False

            self.amount = float(input("Enter loan amount: "))
            self.interest = float(input("Enter rate of interest: "))
            self.duration = int(input("Enter duration (months): "))

            return True

        except ValueError:
            print("❌ Invalid input! Enter numeric values for amount, interest, duration.")
            return False

    def to_dict(self):
        """Convert the object into a JSON-serializable dictionary."""
        return {
            "Borrower": self.borrower_name,
            "Amount": self.amount,
            "Interest (%)": self.interest,
            "Duration (months)": self.duration
        }

    def add_loan(self):
        """Load existing loans → append new loan → save back."""
        file_name = "loan.json"

        # Load existing data
        loans = []
        if os.path.exists(file_name) and os.path.getsize(file_name) > 0:
            try:
                with open(file_name, "r") as f:
                    loans = json.load(f)
            except json.JSONDecodeError:
                print("⚠️ JSON corrupted — starting new file.")
                loans = []

        # Append the new record
        loans.append(self.to_dict())

        # Save updated list
        with open(file_name, "w") as f:
            json.dump(loans, f, indent=4)

        print(f"✅ Loan for '{self.borrower_name}' saved successfully!")

    def display_loans(self):
        """Display all saved loan records."""
        file_name = "loan.json"

        if not os.path.exists(file_name) or os.path.getsize(file_name) == 0:
            print("❌ No loan records found.")
            return

        try:
            with open(file_name, "r") as f:
                data = json.load(f)

            print("\n--- ALL LOAN RECORDS ---")
            print(json.dumps(data, indent=4))

        except json.JSONDecodeError:
            print("❌ Loan file is corrupted.")


# ----- MAIN EXECUTION -----
loan_obj = Loan()

if loan_obj.get_details():
    loan_obj.add_loan()
    loan_obj.display_loans()
