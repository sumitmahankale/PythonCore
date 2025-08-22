import mysql.connector
import csv

def get_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='Sunita@8208',
        database='python'
    )


def add_employee():
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    dept = input("Enter department: ")
    salary = int(input("Enter salary: "))

    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO employee (name, age, department, salary) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (name, age, dept, salary))
    conn.commit()
    cursor.close()
    conn.close()
    print("Employee added successfully")

def view_employee():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, age, department, salary FROM employee")
    rows = cursor.fetchall()
    if rows:
        print("ID\tName\tAge\tDepartment\tSalary")
        for row in rows:
            print(f"{row[0]}\t{row[1]}\t{row[2]}\t{row[3]}\t{row[4]}")
    else:
        print("No employees found.")
    cursor.close()
    conn.close()

def update_employee():
    try:
        emp_id = int(input("Enter employee ID to update: "))
    except ValueError:
        print("Invalid input. Employee ID must be a number.")
        return
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM employee WHERE id = %s", (emp_id,))
    if cursor.fetchone() is None:
        print("Employee not found.")
        cursor.close()
        conn.close()
        return
    name = input("Enter new name: ")
    try:
        age = int(input("Enter new age: "))
    except ValueError:
        print("Invalid input. Age must be a number.")
        cursor.close()
        conn.close()
        return
    dept = input("Enter new department: ")
    try:
        salary = int(input("Enter new salary: "))
    except ValueError:
        print("Invalid input. Salary must be a number.")
        cursor.close()
        conn.close()
        return
    query = "UPDATE employee SET name = %s, age = %s, department = %s, salary = %s WHERE id = %s"
    cursor.execute(query, (name, age, dept, salary, emp_id))
    conn.commit()
    print("Employee updated successfully.")
    cursor.close()
    conn.close()

def search_employee_by_department():
    dept = input("Enter department to search: ")
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, age, department, salary FROM employee WHERE department = %s", (dept,))
    rows = cursor.fetchall()
    if rows:
        print("ID\tName\tAge\tDepartment\tSalary")
        for row in rows:
            print(f"{row[0]}\t{row[1]}\t{row[2]}\t{row[3]}\t{row[4]}")
    else:
        print(f"No employees found in department '{dept}'.")
    cursor.close()
    conn.close()

def export_employee_to_csv():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, age, department, salary FROM employee")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    if not rows:
        print("No employees to export.")
        return
    with open("employees.csv", "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["ID", "Name", "Age", "Department", "Salary"])
        writer.writerows(rows)
    print("Employees exported successfully to employees.csv.")

def delete_employee():
    try:
        emp_id = int(input("Enter employee ID to delete: "))
    except ValueError:
        print("Invalid input. Employee ID must be a number.")
        return
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM employee WHERE id = %s", (emp_id,))
    if cursor.fetchone() is None:
        print("Employee not found.")
        cursor.close()
        conn.close()
        return
    cursor.execute("DELETE FROM employee WHERE id = %s", (emp_id,))
    conn.commit()
    print("Employee deleted successfully.")
    cursor.close()
    conn.close()

def main():
    while True:
        print("\nEmployee Management System")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Search Employee by Department")
        print("5. Export Employees to CSV")
        print("6. Delete Employee")
        print("7. Exit")
        choice = input("Enter your choice (1-7): ")
        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employee()
        elif choice == '3':
            update_employee()
        elif choice == '4':
            search_employee_by_department()
        elif choice == '5':
            export_employee_to_csv()
        elif choice == '6':
            delete_employee()
        elif choice == '7':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
