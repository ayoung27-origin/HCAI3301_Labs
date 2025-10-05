from mymodule_Adriana_Young import pay_calculator

print("Welcome to Employee Weekly Pay Calculator!")

# prompt user and change data type from str to float
hourly_wage = float(input("Enter Hourly Wage: "))
total_regular_hours = float(input("Enter Total Regular Hours: "))
total_overtime_hours = float(input("Enter Total Overtime Hours: "))

# call pay_calculator function from module
total_weekly_pay = pay_calculator(total_regular_hours,hourly_wage,total_overtime_hours)

#format the output
total_weekly_pay_formatted = f"${total_weekly_pay:.2f}"
print("Total weekly pay:", total_weekly_pay_formatted)
