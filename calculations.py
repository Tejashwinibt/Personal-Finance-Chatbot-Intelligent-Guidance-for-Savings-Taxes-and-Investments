def calculate_savings(monthly_income, monthly_expenses):
    return monthly_income - monthly_expenses

def estimate_tax(income):
    if income <= 250000:
        return 0
    elif income <= 500000:
        return income * 0.05
    elif income <= 1000000:
        return income * 0.2
    else:
        return income * 0.3