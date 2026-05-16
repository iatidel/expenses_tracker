from database import add_expense, view_expenses, summary_by_category

def main():
    while True:
        print("\n==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Summary by Category")
        print("4. Exit")

        choice = input("\nChoose an option (1-4): ")

        if choice == '1':
            category = input("Category (e.g. Food, Trasnport, Bills):")
            amount = float(input("Amount: "))
            date = input("Date (YYYY-MM-DD): ")
            description = input("Description: ")
            add_expense(category, amount, date, description)

        elif choice == '2':
            view_expenses()

        elif choice == '3':
            summary_by_category()

        elif choice == '4':
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1-4.")

if __name__ == "__main__":
    main()
    