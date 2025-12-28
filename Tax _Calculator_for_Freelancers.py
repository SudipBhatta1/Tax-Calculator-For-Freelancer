print("--- Freelance Tax Calculator ---")

income_input = input("Enter your total income: ")
expenses_input = input("Enter your total expenses: ")

income = float(income_input)
expenses = float(expenses_input)

taxable_income = income - expenses

if taxable_income < 0:
    taxable_income = 0

tax = 0

if taxable_income <= 10000:
    tax = taxable_income * 0.10
elif taxable_income <= 50000:
    tax = (10000 * 0.10) + ((taxable_income - 10000) * 0.20)
else:
    tax = (10000 * 0.10) + (40000 * 0.20) + ((taxable_income - 50000) * 0.30)

take_home_pay = taxable_income - tax

print("\n--- RESULTS ---")
print("Taxable Income:", round(taxable_income, 2))
print("Tax Owed:", round(tax, 2))
print("Take Home Pay:", round(take_home_pay, 2))