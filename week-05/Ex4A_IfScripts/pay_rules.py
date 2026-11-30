pay_rate = 12.50
hours_worked = 20

if hours_worked > 40:
    normal_pay = 40 * pay_rate
    overtime_hours = hours_worked - 40
    overtime_pay = overtime_hours * pay_rate * 1.5
    gross_pay = normal_pay + overtime_pay
else:
    gross_pay = hours_worked * pay_rate

    # Displaying output
    print(f"Gross pay: ${gross_pay:.2f}")

