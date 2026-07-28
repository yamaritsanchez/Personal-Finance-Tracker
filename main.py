# Personal Finance Tracking Program
# CIS-30A Course Project

# Import custom module
import finance_module


# Class 1: Finance
class Finance:

    # Constructor
    def __init__(self, income, expenses):
        self.income = income
        self.expenses = expenses

    # Method to calculate total expenses
    def total_expenses(self):
        return sum(self.expenses)


# Class 2: Budget
class Budget:

    # Constructor
    def __init__(self, savings_goal):
        self.savings_goal = savings_goal

    # Method to display savings goal
    def display_goal(self):
        print("Savings Goal: $", self.savings_goal)


# Subclass
class MonthlyBudget(Budget):

    # Method
    def monthly_report(self, balance):
        print("Monthly Remaining Balance: $", balance)



# Function to get expenses
def get_expenses():

    expenses = []

    while True:
        try:
            expense = float(input("Enter an expense amount (0 to finish): "))

            if expense == 0:
                break

            expenses.append(expense)

        except ValueError:
            print("Please enter numbers only.")

    return expenses



# Function to save report
def save_report(income, expenses, savings, balance):

    file = open("budget_summary.txt", "w")

    file.write("Personal Finance Summary\n")
    file.write("------------------------\n")
    file.write("Income: $" + str(income) + "\n")
    file.write("Expenses: $" + str(expenses) + "\n")
    file.write("Savings Goal: $" + str(savings) + "\n")
    file.write("Remaining Balance: $" + str(balance))

    file.close()



# Main program

print("Welcome to Personal Finance Tracker")

# Error detection for income
try:
    income = float(input("Enter your monthly income: "))

except ValueError:
    print("Invalid income. Program ending.")
    exit()


# Get expenses
expense_list = get_expenses()


# Ask savings goal
savings_goal = float(input("Enter your savings goal: "))


# Create object
finance = Finance(income, expense_list)

budget = MonthlyBudget(savings_goal)


# Calculate expenses
total = finance.total_expenses()


# Use custom module function
balance = finance_module.calculate_balance(income, total)


# Display results
print("\n----- Budget Summary -----")

print("Income: $", income)

print("Total Expenses: $", total)

budget.display_goal()

budget.monthly_report(balance)


# Conditional statement
if balance >= savings_goal:
    print("You are meeting your savings goal!")

else:
    print("Try reducing expenses to reach your savings goal.")


# Save to text file
save_report(income, total, savings_goal, balance)

print("\nReport saved to budget_summary.txt")
