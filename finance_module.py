# Custom module for Personal Finance Tracking Program

# Function to calculate remaining money
def calculate_balance(income, expenses):
    balance = income - expenses
    return balance


# Function to calculate savings percentage
def calculate_savings_percentage(savings, income):
    if income == 0:
        return 0
    
    percentage = (savings / income) * 100
    return percentage
