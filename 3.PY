# ps1c.py
# Find best savings rate to afford down payment in 36 months using bisection search

annual_salary = float(input("Enter the starting salary: "))

# Constants
total_cost = 1000000
portion_down_payment = 0.25
down_payment = total_cost * portion_down_payment
r = 0.04
semi_annual_raise = 0.07
months = 36
epsilon = 100  # acceptable error

# Bisection search bounds (0 to 1 scaled by 10000)
low = 0
high = 10000
steps = 0
best_rate = None

# Function to calculate savings in 36 months for a given rate
def calculate_savings(rate):
    current_savings = 0
    monthly_salary = annual_salary / 12
    for month in range(1, months + 1):
        current_savings += current_savings * (r / 12)
        current_savings += monthly_salary * rate
        if month % 6 == 0:
            monthly_salary *= (1 + semi_annual_raise)
    return current_savings

# Check if it is possible even with 100% savings
max_savings = calculate_savings(1.0)
if max_savings < down_payment - epsilon:
    print("It is not possible to pay the down payment in three years.")
else:
    while True:
        steps += 1
        mid = (low + high) // 2
        rate = mid / 10000
        savings = calculate_savings(rate)

        if abs(savings - down_payment) <= epsilon:
            best_rate = rate
            break
        elif savings < down_payment:
            low = mid
        else:
            high = mid

    print("Best savings rate:", round(best_rate, 4))
    print("Steps in bisection search:", steps)
