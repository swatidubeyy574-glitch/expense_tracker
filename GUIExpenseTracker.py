import tkinter as tk
from tkinter import messagebox

ExpensesList = []

def add_expense():
    date = entry_date.get()
    category = entry_category.get()
    desc = entry_desc.get()
    amount = entry_amount.get()

    if date == "" or category == "" or desc == "" or amount == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    expense = {
        "Date": date,
        "Category": category,
        "Description": desc,
        "Amount": float(amount)
    }

    ExpensesList.append(expense)
    messagebox.showinfo("Success", "Expense Added!")

    entry_date.delete(0, tk.END)
    entry_category.delete(0, tk.END)
    entry_desc.delete(0, tk.END)
    entry_amount.delete(0, tk.END)

def view_expenses():
    text_box.delete("1.0", tk.END)
    if not ExpensesList:
        text_box.insert(tk.END, "No expenses added\n")
    else:
        for i, e in enumerate(ExpensesList, start=1):
            text_box.insert(tk.END, f"{i}. {e['Date']} | {e['Category']} | {e['Description']} | ₹{e['Amount']}\n")

def total_expense():
    total = sum(e["Amount"] for e in ExpensesList)
    messagebox.showinfo("Total Expense", f"Total = ₹ {total}")

# Window
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("400x500")

# Labels & Inputs
tk.Label(root, text="Date").pack()
entry_date = tk.Entry(root)
entry_date.pack()

tk.Label(root, text="Category").pack()
entry_category = tk.Entry(root)
entry_category.pack()

tk.Label(root, text="Description").pack()
entry_desc = tk.Entry(root)
entry_desc.pack()

tk.Label(root, text="Amount").pack()
entry_amount = tk.Entry(root)
entry_amount.pack()

# Buttons
tk.Button(root, text="Add Expense", command=add_expense).pack(pady=5)
tk.Button(root, text="View Expenses", command=view_expenses).pack(pady=5)
tk.Button(root, text="Total Expense", command=total_expense).pack(pady=5)

# Output Box
text_box = tk.Text(root, height=10)
text_box.pack()

root.mainloop()



