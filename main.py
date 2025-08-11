# Loan Eligibility Calculator

def loan_eligibility():
    print("=== Loan Eligibility Calculator ===\n")
    
    income = float(input("Enter your monthly income ($): "))
    loan_amount = float(input("Enter the loan amount you want ($): "))
    credit_score = int(input("Enter your credit score: "))
    monthly_debt = float(input("Enter your total monthly debt ($): "))

    # Debt-to-Income Ratio
    dti_ratio = (monthly_debt / income) * 100

    print(f"\nDebt-to-Income Ratio: {dti_ratio:.2f}%")

    # Simple eligibility rules
    if credit_score >= 650 and dti_ratio <= 40 and loan_amount <= income * 10:
        print("✅ Approved: You meet the eligibility requirements!")
    else:
        print("❌ Not Approved: You do not meet the eligibility requirements.")

loan_eligibility()
