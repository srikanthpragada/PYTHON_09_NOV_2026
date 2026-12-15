import sqlite3
import dbutil

from contextlib import closing


def read_integer(prompt, field_name):
    value = input(prompt).strip()
    try:
        return int(value)
    except ValueError:
        raise ValueError(f"{field_name} must be a whole number.") from None


def main():
    try:
        employee_id = read_integer("Enter employee ID: ", "ID")
        fullname = input("Enter full name: ").strip()
        job = input("Enter job: ").strip()
        salary = read_integer("Enter salary: ", "Salary")

        if employee_id <= 0:
            raise ValueError("ID must be a positive number.")
        if not fullname:
            raise ValueError("Full name cannot be empty.")
        if len(fullname) > 30:
            raise ValueError("Full name cannot exceed 30 characters.")
        if not job:
            raise ValueError("Job cannot be empty.")
        if len(job) > 10:
            raise ValueError("Job cannot exceed 10 characters.")
        if salary <= 100000:
            raise ValueError("Salary must be greater than 100000.")
    except ValueError as ex:
        print(f"Invalid employee data: {ex}")
        return

    try:
        with closing(sqlite3.connect(dbutil.DBNAME)) as con:
            with con:
                con.execute(
                    "INSERT INTO employees (id, fullname, job, salary) "
                    "VALUES (?, ?, ?, ?)",
                    (employee_id, fullname, job, salary),
                )
    except sqlite3.IntegrityError as ex:
        print(f"Could not add employee: {ex}")
    except sqlite3.Error as ex:
        print(f"Database error: {ex}")
    else:
        print(f"Employee {fullname} (ID {employee_id}) added successfully.")


if __name__ == "__main__":
    main()
