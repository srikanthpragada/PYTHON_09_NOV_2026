def insert_new_row(table_name, column_values):
    """
    Inserts a new row into the specified table with the given column values.

    :param table_name: Name of the table to insert into.
    :param column_values: A dictionary where keys are column names and values are the corresponding values to insert.
    """
    import sqlite3
    import dbutil

    # Connect to the database
    con = sqlite3.connect(dbutil.DBNAME)
    cur = con.cursor()

    # Prepare the SQL statement
    columns = ', '.join(column_values.keys())
    placeholders = ', '.join(['?'] * len(column_values))
    sql = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"

    try:
        # Execute the insertion
        cur.execute(sql, tuple(column_values.values()))
        con.commit()  # Make insertion permanent
        print("Inserted new row successfully!")
    except Exception as ex:
        print("Error:", ex)
    finally:
        cur.close()
        con.close()



def delete_row_by_id(id : int) -> bool:
    """
    Deletes a row from the employees table based on the provided ID.

    :param id: The ID of the employee to delete.
    :return: True if the deletion was successful, False otherwise.
    """
    import sqlite3
    import dbutil

    # Connect to the database
    con = sqlite3.connect(dbutil.DBNAME)
    cur = con.cursor()

    try:
        # Execute the deletion
        cur.execute("DELETE FROM employees WHERE id = ?", (id,))
        con.commit()  # Make deletion permanent
        if cur.rowcount == 1:
            print("Deleted employee successfully!")
            return True
        else:
            print("Employee ID not found!")
            return False
    except Exception as ex:
        print("Error:", ex)
        return False
    finally:
        cur.close()
        con.close()


def update_employee_salary(id: int, new_salary: int) -> bool:
    """
    Updates the salary of an employee based on the provided ID.

    :param id: The ID of the employee whose salary is to be updated.
    :param new_salary: The new salary value to set.
    :return: True if the update was successful, False otherwise.
    """
    import sqlite3
    import dbutil

    # Connect to the database
    con = sqlite3.connect(dbutil.DBNAME)
    cur = con.cursor()

    try:
        # Execute the update
        cur.execute("UPDATE employees SET salary = ? WHERE id = ?", (new_salary, id))
        con.commit()  # Make update permanent
        if cur.rowcount == 1:
            print("Updated salary successfully!")
            return True
        else:
            print("Employee ID not found!")
            return False
    except Exception as ex:
        print("Error:", ex)
        return False
    finally:
        cur.close()
        con.close()

