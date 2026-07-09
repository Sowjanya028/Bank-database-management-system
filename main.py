import sqlite3

# Connect to SQLite Database
connection = sqlite3.connect("bank.db")
cursor = connection.cursor()

# -----------------------------
# Create Customers Table
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS Customers(
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL,
    phone TEXT,
    city TEXT
)
""")

# -----------------------------
# Create Accounts Table
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS Accounts(
    account_number INTEGER PRIMARY KEY,
    customer_id INTEGER,
    account_type TEXT,
    balance REAL,
    FOREIGN KEY(customer_id)
    REFERENCES Customers(customer_id)
)
""")

# -----------------------------
# Create Transactions Table
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS Transactions(
    transaction_id INTEGER PRIMARY KEY,
    account_number INTEGER,
    transaction_type TEXT,
    amount REAL,
    FOREIGN KEY(account_number)
    REFERENCES Accounts(account_number)
)
""")

connection.commit()

# ------------------------------------------------
# Insert Sample Data (Only if tables are empty)
# ------------------------------------------------

cursor.execute("SELECT COUNT(*) FROM Customers")
if cursor.fetchone()[0] == 0:

    customers = [
        (1, "Lakshmi", "9876543210", "Kakinada"),
        (2, "Ravi", "9123456789", "Rajahmundry"),
        (3, "Priya", "9988776655", "Visakhapatnam")
    ]

    cursor.executemany(
        "INSERT INTO Customers VALUES (?, ?, ?, ?)",
        customers
    )

cursor.execute("SELECT COUNT(*) FROM Accounts")
if cursor.fetchone()[0] == 0:

    accounts = [
        (1001, 1, "Savings", 25000),
        (1002, 2, "Current", 50000),
        (1003, 3, "Savings", 32000)
    ]

    cursor.executemany(
        "INSERT INTO Accounts VALUES (?, ?, ?, ?)",
        accounts
    )

cursor.execute("SELECT COUNT(*) FROM Transactions")
if cursor.fetchone()[0] == 0:

    transactions = [
        (101, 1001, "Deposit", 5000),
        (102, 1002, "Withdrawal", 2000),
        (103, 1003, "Deposit", 10000)
    ]

    cursor.executemany(
        "INSERT INTO Transactions VALUES (?, ?, ?, ?)",
        transactions
    )

connection.commit()


# ============================================
# Function : List All Customers
# ============================================

def list_customers():

    print("\n------ CUSTOMERS ------")

    cursor.execute("SELECT * FROM Customers")

    rows = cursor.fetchall()

    for row in rows:
        print("--------------------------------")
        print("Customer ID :", row[0])
        print("Name        :", row[1])
        print("Phone       :", row[2])
        print("City        :", row[3])

    print("--------------------------------")


# ============================================
# Function : Customer with Account Details
# ============================================

def customer_account_details():

    print("\n------ CUSTOMER ACCOUNT DETAILS ------")

    cursor.execute("""

    SELECT Customers.customer_name,
           Accounts.account_number,
           Accounts.account_type,
           Accounts.balance

    FROM Customers

    INNER JOIN Accounts

    ON Customers.customer_id = Accounts.customer_id

    """)

    rows = cursor.fetchall()

    for row in rows:
        print("--------------------------------")
        print("Customer Name :", row[0])
        print("Account No    :", row[1])
        print("Account Type  :", row[2])
        print("Balance       :", row[3])

    print("--------------------------------")


# ============================================
# Function : List All Transactions
# ============================================

def list_transactions():

    print("\n------ TRANSACTIONS ------")

    cursor.execute("SELECT * FROM Transactions")

    rows = cursor.fetchall()

    for row in rows:
        print("--------------------------------")
        print("Transaction ID :", row[0])
        print("Account Number :", row[1])
        print("Type           :", row[2])
        print("Amount         :", row[3])

    print("--------------------------------")


# ============================================
# Main Menu
# ============================================

while True:

    print("\n========== BANK DATABASE MANAGEMENT SYSTEM ==========")
    print("1. List All Customers")
    print("2. Find Customer and Account Details")
    print("3. List All Transactions")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        list_customers()

    elif choice == 2:
        customer_account_details()

    elif choice == 3:
        list_transactions()

    elif choice == 4:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")

connection.close()