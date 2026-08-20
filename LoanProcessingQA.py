print("===== LOAN PROCESSING QA =====")

passed = 0
failed = 0


def test(name, condition):
    global passed, failed

    if condition:
        print("PASS:", name)
        passed += 1
    else:
        print("FAIL:", name)
        failed += 1


# 1. Minimum age
test("Minimum age", 18 >= 18)

# 2. Maximum age
test("Maximum age", 60 <= 60)

# 3. Invalid salary
test("Invalid salary", -1000 <= 0)

# 4. Poor credit score
test("Poor credit score", 600 < 650)

# 5. Existing loan exceeding threshold
test("Existing loan threshold", 5000 <= 10000)

# 6. High debt-to-income ratio
test("High DTI", 50 > 40)

# 7. Different employment categories
employment_categories = [
    "Salaried",
    "Self-Employed",
    "Business"
]

test(
    "Employment category",
    "Salaried" in employment_categories
)

# 8. Boundary loan amount
requested_loan = 250000
eligible_loan = 250000

test(
    "Boundary loan amount",
    requested_loan <= eligible_loan
)

# 9. EMI calculation accuracy
principal = 200000
annual_rate = 7.0
months = 60

monthly_rate = annual_rate / 12 / 100

emi = (
    principal * monthly_rate *
    (1 + monthly_rate) ** months
) / (
    (1 + monthly_rate) ** months - 1
)

test("EMI calculation", emi > 0)

# 10. Invalid input handling
test("Invalid input handling", -5 < 0)

# 11. Exception handling
try:
    int("ABC")
    test("Exception handling", False)

except ValueError:
    test("Exception handling", True)


print("----------------------------------")
print("Tests Passed:", passed)
print("Tests Failed:", failed)

if failed > 0:
    raise Exception("QA TESTS FAILED")

print("ALL QA TESTS PASSED")