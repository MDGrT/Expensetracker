import pandas as pd
import sys
import seaborn as sns
import matplotlib.pyplot as plt
from datetime import date
from datetime import datetime
import csv
import os


def main():
    if not os.path.exists("Expenses.csv"):
        create_file()

    print("Expense Tracker Menu:")
    print("1. Add Expense")
    print("2. View Expense")
    print("3. Delete Expense")
    print("4. Generate Summary")
    print("5. Exit")

    while True:
        choice = (input("Enter Menu Number: ").strip())
        if choice == "1":
            date_input = input("Enter date [YYYY-MM-DD, default = today]: ").strip()
            if date_input == "":
                expense_date = date.today()
            else:
                expense_date = datetime.strptime(date_input, "%Y-%m-%d").date()
            category = input("Category: ").strip().capitalize()
            amount = float(input("Amount: ").strip())
            description = input("Enter description: ").strip().capitalize()
            
            add_expenses(expense_date, category, amount, description)
        
        elif choice == "2":
            print(view_expenses())
        
        elif choice == "3":
            index = int(input("Enter index to delete:"))
            delete_expenses(index)
        
        elif choice == "4":
            generate_summary()
        
        elif choice == "5":
            sys.exit()
        
        else:
            print("Invalid Menu!!")


def add_expenses(date, category, amount, description):
    df = pd.read_csv("Expenses.csv")
    expense = {
        "Date": date,
        "Category": category,
        "Amount": amount,
        "Description": description
    }
    df = pd.concat([df, pd.DataFrame([expense])], ignore_index=True)
    df.to_csv("Expenses.csv",  index=False)
    print("Expense updated!")



def view_expenses():
    df = pd.read_csv("Expenses.csv")

    return df

def delete_expenses(i):
    df = pd.read_csv("Expenses.csv")
    if 0 <= i <= len(df):
        df = df.drop(i)
        df.to_csv("Expenses.csv", index=False)
        print("Expense Successfully Deleted!")
    else:
        print("Invalid Index")
    
def generate_summary():
    print("Generate Summary Menu:")
    print("1. By Category")
    print("2. By Date")
    choice = input("Enter menu number: ").strip()
    df = pd.read_csv("Expenses.csv")
    by_category = df.groupby("Category", as_index=False)["Amount"].sum()
    df["Date"] = pd.to_datetime(df["Date"])
    df.set_index("Date", inplace=True)
    month_total = df.resample("ME")["Amount"].sum()
    if choice == "1":
        sns.barplot(x="Amount", y="Category", data=by_category)
        plt.title("By Category")
        return plt.show()
    elif choice == "2":
        plt.figure(figsize=(8, 6))
        month_total.plot()
        plt.title("Monthly Amount Trend")
        plt.ylabel("Amount")
        return plt.show()
    

def create_file():
    with open("Expenses.csv", "a") as file:
        fieldnames = ["Date", "Category", "Amount", "Description"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        



if __name__ == "__main__":
    main()
