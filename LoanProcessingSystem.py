print("===== LOAN PROCESSING SYSTEM =====")

# Customer details
customer_id = "C101"
age = 30
salary = 50000
existing_loan = 5000
credit_score = 750
employment_type = "Salaried"
requested_loan = 200000
tenure = 5

# Debt-to-income ratio
dti = (existing_loan / salary) * 100

# Eligible loan amount
eligible_loan = salary * 5

# Interest rate based on credit score
if credit_score >= 750:
    interest_rate = 7.0
elif credit_score >= 650:
    interest_rate = 8.5
else:
    interest_rate = 10.0

# EMI calculation
monthly_rate = interest_rate / 12 / 100
months = tenure * 12

emi = (
    requested_loan * monthly_rate *
    (1 + monthly_rate) ** months
) / (
    (1 + monthly_rate) ** months - 1
)

# Loan approval conditions
approved = (
    18 <= age <= 60
    and salary > 0
    and credit_score >= 650
    and dti <= 40
    and requested_loan <= eligible_loan
)

# Display results
print("Customer ID:", customer_id)
print("Age:", age)
print("Monthly Salary:", salary)
print("Existing Loan:", existing_loan)
print("Credit Score:", credit_score)
print("Employment Type:", employment_type)
print("Requested Loan:", requested_loan)
print("Loan Tenure:", tenure, "years")

print("----------------------------------")

print("Debt-to-Income Ratio:", round(dti, 2), "%")
print("Eligible Loan Amount:", eligible_loan)
print("Interest Rate:", interest_rate, "%")
print("EMI:", round(emi, 2))

if approved:
    print("Loan Status: APPROVED")
else:
    print("Loan Status: REJECTED")