department_totals = {}
total_salary = 0
employee_count = 0
highest_salary = 0
highest_paid_employee = ""

file = open("employees.txt", "r")

for line in file:
    data = line.strip().split(",")

    name = data[0]
    department = data[1]
    salary = int(data[2])

    total_salary += salary
    employee_count += 1

    if department in department_totals:
        department_totals[department] += salary
    else:
        department_totals[department] = salary

    if salary > highest_salary:
        highest_salary = salary
        highest_paid_employee = name

file.close()

average_salary = total_salary / employee_count

print("Employee Salary Report")
print("----------------------")
print("Total Employees:", employee_count)
print("Total Salary:", total_salary)
print("Average Salary:", average_salary)
print("Highest Paid Employee:", highest_paid_employee, "-", highest_salary)

print("\nDepartment Salary Totals")
print("------------------------")

for department, total in department_totals.items():
    print(department, ":", total)