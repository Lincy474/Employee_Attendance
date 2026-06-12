import oracledb
from datetime import datetime, date, timedelta

# ---------------- ORACLE CONNECTION ----------------
import oracledb
from datetime import datetime, date

# ---------------- ORACLE CONNECTION ----------------
connection = oracledb.connect(
    user="lincydb",
    password="lincydb",
    dsn="localhost:1521/XE"   # change if needed
)
print("Successfully connected to Oracle Database")

cursor = connection.cursor()

# ---------------- USER INPUT ----------------
emp_name = input("Enter Employee Name: ")
punch_Time = input("Do you want to Punch-IN or punch_out, please press 'I' to punch_in or 'O' to punch_out : ")
punch_in =""
punch_out =""
WORKING_HOURS = 8
#leave_days = int(input("Enter Total Leave Taken: "))

today = date.today()
if(punch_Time == 'I'):
 punch_in = datetime.now()
 punch_out = punch_in + timedelta(hours=WORKING_HOURS)

else:
 print("Invalid Input..")

# ---------------- EMPLOYEE LOGIN ----------------
cursor.execute(
    "SELECT emp_id FROM employees WHERE emp_name = :name",
    {"name": emp_name}
)
row = cursor.fetchone()

if row:
    emp_id = row[0]
    print(f"Punch time will be added for your employee id: {emp_id}")
else:
    cursor.execute(
        "INSERT INTO employees (emp_name) VALUES (:name)",
        {"name": emp_name}
    )
    connection.commit()

    cursor.execute(
        "SELECT emp_id FROM employees WHERE emp_name = :name",
        {"name": emp_name}
    )
    emp_id = cursor.fetchone()[0]
    print(f"New employee has been added and here's the employee id: {emp_id}")


# ---------------- INSERT ATTENDANCE ----------------
cursor.execute("""
INSERT INTO attendance (emp_id, work_date, punch_in, punch_out)
VALUES (:emp_id, :work_date, :punch_in, :punch_out)
""", {
    "emp_id": emp_id,
    "work_date": today,
    "punch_in": punch_in,
    "punch_out": punch_out
})
connection.commit()
print(f"Punch time has been added for empployee ID: {emp_id}")
