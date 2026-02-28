#Personal Expense Tracker

def add_expense(item, amount, category):
    with open("expenses.txt", "a") as file:
        file.write(f"{item},{amount},{category}\n")
    print(f" Expense added: {item} - ${amount}")

def show_expenses():
    print("\n=== All Expenses ===")
    total = 0
    
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")
                item     = data[0]
                amount   = float(data[1])
                category = data[2]
                total   += amount
                print(f"{item:20} ${amount:8.2f}  [{category}]")
        
        print(f"\nTotal Spent: ${total:.2f}")
    
    except FileNotFoundError:
        print("No expenses found yet!")

# Add some expenses
add_expense("Laptop Stand", 25.99, "Work")
add_expense("Python Book", 15.00, "Education")
add_expense("Coffee", 3.50, "Food")
add_expense("VS Code Theme", 9.99, "Work")

#Show all
show_expenses()
