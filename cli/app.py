# Expense tracker app
# Developed by Nehemia Greenwell

import csv
expenses = []

def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    expenses.append("name:name", "amount:amount")
    print("Expense added")
    
def show_expenses():
    if not expenses:
        print("No expenses found")
    else:
        print("\nExpenses")
        for i, exp in enumerate(expenses):
            print(f"{i+1}.{exp['name']} - {exp['amount']}")
            
def total_expense():
    total = sum(exp['amount'] for exp in expenses)
    print("Total expenses:", total)

def save_expenses():
   with open("expenses.csv","w", newline="") as file:
     writer = csv.writer(file)
     writer.writerow(['Name', 'Amount'])
     for exp in expenses:
       writer.writerow([exp["name"], exp["amount"]])

def load_expenses():
  try:
    with open("expenses.csv", "r") as file:
      reader = csv.DictReader(file)
      for row in reader:
        expenses.append({
       "name": row["name"],
       "amount": float(row["amount"])   
      })
  except:
    pass
    
# Menu loop
while True:
  print("\n1.Add expense")
  print("2.View expenses")
  print("3.Total expenses")
  print("4.Exit")
  choice = input("Enter choice: ")
  if choice == "1":
    add_expense()
  elif choice == "2":
    show_expenses()
  elif choice == "3":
    total_expense()
  elif choice == "4":
    save_expenses()
    print("Expenses Saved. Exiting...")
    break
  else:
    print("Invalid choice")
 
 