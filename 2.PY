# ps1b.py
# Calculate months required with semi-annual salary raise

annual_salary = float(input("Enter your starting annual salary: "))
portion_saved = float(input("Enter the percent of your salary to save, as a decimal: "))
total_cost = float(input("Enter the cost of your dream home: "))
semi_annual_raise = float(input("Enter the semi-annual raise, as a decimal: "))

# Assumptions
portion_down_payment = 0.25
current_savings = 0
r = 0.04
monthly_salary = annual_salary / 12

down_payment = total_cost * portion_down_payment
months = 0

while current_savings < down_payment:
    # Monthly investment return
    current_savings += current_savings * (r / 12)
    # Monthly saving
    current_savings += monthly_salary * portion_saved
    months += 1

    # Apply raise every 6 months
    if months % 6 == 0:
        annual_salary *= (1 + semi_annual_raise)
        monthly_salary = annual_salary / 12

print("Number of months:", months)