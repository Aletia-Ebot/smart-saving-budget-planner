#=================================================
# Smart Saving & Budget Planner
#=================================================
#--- Phase 2: Expense Collection - this phase is responsible for collected, storing and calculating the total of  the user's expenses. 
    # So, for a more realistic saving & budgeting, the user is required to exhause their expenses list

expenses = []      # This list will store all expenses entered by the user
total_expenses = 0   # initially, user hasn't entered any expense yet, so the expense sum is 0

print("List ALL your expenses below.")
while True:                  # means keep asking until something tells you to stop, in this case the word 'done'
    expense_name = input("\nExpense Name: ")  # Collect the expense name
    if expense_name.lower() == "done":         # regarless of the case, this for loops checks if the user entered 'done', becasue we want to stop collecting expenses when the user has exhausted their expense
        break
    raw_amount = input("Expense Amount: ")   # How much is does the expense costs
    cleaned_amount = raw_amount.replace(",", "").replace(" ", "")   # make it easy for Python to pasrse the entered amount from a string to a number. Python doesn't directly convert strings with comma and space into a number. so we need to remove both.
    expense_amount =  int(cleaned_amount)
    expense = {         # This is a dictionary of the collected name and amount for the expenses,store one expense as a name-amount pair
        "name": expense_name.capitalize(),   # Will displace the names in sentence case with .capitalize() object
        "amount": expense_amount
        }
    print("Enter 'done' after exhausting all expenses.")
    expenses.append(expense)   # Add each expense the user enters into the expense list
    total_expenses += expense_amount # OR total_expenses += expense['amount']  # calculate the total sum of the expenses
    
print("\n\t=============================")
print("\tYour Expenses: ")
print("\t=============================")

for expense in expenses:
    print(
          f"{expense['name']}: ",
          f"{expense['amount']:,} (FCFA)"
          )
print(f"\nYour Total Expenses: {total_expenses:,} FCFA\n")