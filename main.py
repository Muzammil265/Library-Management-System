import mysql.connector
from datetime import date

# DATABASE CONNECTION
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Muzammil@265",
    database="library_db"
)

cursor = db.cursor()

# ADD STUDENT
def add_student():
    name = input("Enter student name: ")
    department = input("Enter department: ")
    phone = input("Enter phone number: ")

    query = "INSERT INTO Students(name, department, phone) VALUES(%s,%s,%s)"
    values = (name, department, phone)

    cursor.execute(query, values)
    db.commit()

    print("Student added successfully!")

# ADD BOOK
def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    copies = int(input("Enter available copies: "))

    query = "INSERT INTO Books(title, author, available_copies) VALUES(%s,%s,%s)"
    values = (title, author, copies)

    cursor.execute(query, values)
    db.commit()

    print("Book added successfully!")

# ISSUE BOOK
def issue_book():
    student_id = int(input("Enter student ID: "))
    book_id = int(input("Enter book ID: "))

    cursor.execute(
        "SELECT available_copies FROM Books WHERE book_id=%s",
        (book_id,)
    )

    result = cursor.fetchone()

    if result and result[0] > 0:

        query = """
        INSERT INTO Transactions
        (student_id, book_id, issue_date, status)
        VALUES(%s,%s,%s,%s)
        """

        values = (student_id, book_id, date.today(), "Issued")

        cursor.execute(query, values)

        cursor.execute(
            "UPDATE Books SET available_copies = available_copies - 1 WHERE book_id=%s",
            (book_id,)
        )

        db.commit()

        print("Book issued successfully!")

    else:
        print("Book not available!")

# RETURN BOOK
def return_book():
    transaction_id = int(input("Enter transaction ID: "))

    cursor.execute(
        """
        SELECT book_id FROM Transactions
        WHERE transaction_id=%s
        """,
        (transaction_id,)
    )

    result = cursor.fetchone()

    if result:

        book_id = result[0]

        cursor.execute(
            """
            UPDATE Transactions
            SET return_date=%s, status='Returned'
            WHERE transaction_id=%s
            """,
            (date.today(), transaction_id)
        )

        cursor.execute(
            """
            UPDATE Books
            SET available_copies = available_copies + 1
            WHERE book_id=%s
            """,
            (book_id,)
        )

        db.commit()

        print("Book returned successfully!")

    else:
        print("Transaction not found!")

# VIEW ISSUED BOOKS
def view_issued_books():

    query = """
    SELECT
    Transactions.transaction_id,
    Students.name,
    Books.title,
    Transactions.issue_date,
    Transactions.status

    FROM Transactions

    JOIN Students
    ON Transactions.student_id = Students.student_id

    JOIN Books
    ON Transactions.book_id = Books.book_id
    """

    cursor.execute(query)

    records = cursor.fetchall()

    print("\nIssued Books:\n")

    for row in records:
        print(row)

def view_students():
    query="""
    SELECT student_id,name FROM
    Students
    """
    cursor.execute(query)
    records = cursor.fetchall()
    print("\n Students Details:\n")
    for row in records:
        print(row)

# MENU
while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Add Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. View Issued Books")
    print("6. View Students")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_student()

    elif choice == '2':
        add_book()

    elif choice == '3':
        issue_book()

    elif choice == '4':
        return_book()

    elif choice == '5':
        view_issued_books()

    elif choice == '6':
        view_students()
        
    elif choice == '7':
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
