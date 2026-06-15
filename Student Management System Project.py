# Imports sqlite library
import sqlite3

# Creates the database to store student records and also creates cursor to execute SQL commands
def create_database():
    connect = sqlite3.connect("Student_Records.db")  # Creates/connects to database file
    cursor = connect.cursor()  # Allows execution of SQL commands
    return connect, cursor

# Creates the table of student records
def create_table(cursor):
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (   -- prevents error if table already exists
        first_name TEXT,
        last_name TEXT,
        ID INTEGER PRIMARY KEY AUTOINCREMENT,  -- auto-generates unique ID
        course TEXT,
        grade TEXT 
        )
    """)

# Inserts a student record into the table
def insert_studentrecords(cursor, first_name, last_name, course, grade):
    cursor.execute(
        "INSERT INTO students (first_name, last_name, course, grade) VALUES (?, ?, ?, ?)",
        (first_name, last_name, course, grade)
    )

# Displays all records in the table
def view_students(cursor):
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()  # Gets all rows
    
    print("\nStudent Records:")
    for row in records:
        print(row)

def main():
    # Step 1: create database + cursor
    connect, cursor = create_database()
    
    # Step 2: create table
    create_table(cursor)
    
    # Step 3: get user input
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    course = input("Enter course: ")
    grade = input("Enter grade: ")
    
    # Step 4: insert data
    insert_studentrecords(cursor, first_name, last_name, course, grade)
    
    # Step 5: save changes
    connect.commit()
    
    # Step 6: display records
    view_students(cursor)
    
    # Step 7: close connection
    connect.close()

# Runs the program
if __name__ == "__main__":
    main()