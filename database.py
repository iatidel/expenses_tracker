import pymysql

def connect():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="Iatidel@1994",
        database="expense_tracker"
    )

def add_expense(category, amout, date, description):
    db = connect()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO expenses (category, amount, date, description) VALUES (%s, %s, %s, %s)",
        (category, amout, date, description)
    )
    db.commit() 
    db.close()
    print("Expense added successfully.")

def view_expenses():
    db = connect()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    db.close()
    if not rows:
        print("No expenses found.")
    else:
        print("\n--- All Expenses ---")
        print(f"{'ID':<5} {'Category':<15} {'Amount':<10} {'Date':<15} {'Description'}")
        print("-" * 60)
        for row in rows:
            print(f"{row[0]:<5} {row[1]:<15} ${row[2]:<10} {str(row[3]):<15} {row[4]}")   

def summary_by_category():
    db = connect()
    cursor = db.cursor()
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    rows = cursor.fetchall()
    db.close()
    print("\n--- Summary by Category ---")
    print(f"{'Category':<15} {'Total Amount'}" )
    print("-" * 25)
    for row in rows:
        print(f"{row[0]:<15} {row[1]}")



    