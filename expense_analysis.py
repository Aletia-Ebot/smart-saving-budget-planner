#===============================================
# Smart Saving & Budget Planner
#===============================================
# --- Phase 3: Expense Analysis: this phase is responsible for calculating the total expenses, connect it with the monthly income to produce the Available income

import income_collection # We need the monthlt income, so income_collection is imported
import expense_collection    # We also need the total expenses, expense_collection is imported

monthly_earnings = income_collection.monthly_income    # Tell python to assign monthly income to monthly_earnings. It can be any name, just make sure you are consistent.
total_expenditure = expense_collection.total_expenses   # Also tell python to assign total expenses to total_expenditure

recommended_savings = int(monthly_earnings * 0.20)  # Calculate 20% of the monthy income, this it the recommended savings. Convert to an integer if not the result will be a float.
available_cash = monthly_earnings - recommended_savings # after you've removed your savings, call the rest , available_cash

final_balance = available_cash - total_expenditure  # after you have subtracted the total expenditures from the available cash, call it final balance

print("\n\t=================================")
print("\tMonthly Report")
print("\t=================================")
# Printing the respective results
print(f"Monthy Income: {monthly_earnings:,} FCFA")
print(f"Recommended Saving Amount (20%): {recommended_savings:,} FCFA")
print(f"Amount left after Saving: {available_cash:,} FCFA")
print(f"Total Expenses: {total_expenditure:,} FCFA")
print(f"\nFinal Balance: {final_balance:,} FCFA")


if final_balance == 0:
    print("\nAnalysis Shows That You Need to Increase Your Monthly Income!\n")
elif final_balance < 0:
    print("\nYou Current Expenses are Higher Than Available Amount After Saving.")
    print("Suggestions:\n- Reduce expenses\n- Increase income\n- Adjust savings target(not advisable)\n")
else:
    print(f"\nYou still Have: {final_balance:,} FCFA left for any Emergencies!\n")