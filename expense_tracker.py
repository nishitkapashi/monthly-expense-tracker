from datetime import date
total_expenses = []
def add_expense():
  amount = float(input("enter amount spend:"))
  category = input("enter category:")
  today = date.today()
  today_str = str(today)
  expense = {
  "amount": amount,
  "category": category,
  "date": today_str
  }
  total_expenses.append(expense)
  print("expense added\n")

def monthly_expense():
 month_exp = {}
 for exp in total_expenses:
   month = exp["date"][:7]

  if month not in month_exp:
    month_exp[month] =[]

  month_exp[month].append(exp)
return month_exp
