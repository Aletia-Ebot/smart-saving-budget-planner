# =======================================
# Smart Saving & Budget Planner
# =======================================
# --- PHASE 5: WEALTH PROJECTION SYSTEM - The phase records the consistent saving 
    # efforts of the user
    
import saving_goal_system 


monthly_savings = saving_goal_system.monthly_income
monthly_savings_amount = saving_goal_system.saving_amount
yearly_wealth_projection = (12*monthly_savings_amount)  # 12 months * monthly savings, divided by 1 month; that's the mathematics


print(f"\nYour Monthly Income is: {monthly_savings:,} FCFA")
print(f"If you consistently save {monthly_savings_amount:,} FCFA, \nYour projected savings after 1 year is:  {yearly_wealth_projection:,} FCFA")

while True:
    decision = input("\nDo you want to calculate your wealth? ")
    if decision.upper() == 'YES':
        number_of_years = int(input("\nFor how many number of year? "))
        wealth_saved = number_of_years * yearly_wealth_projection
        print(f"\nYou will save {wealth_saved:,} FCFA in {number_of_years} years")
    elif decision.upper() == 'NO':
        break
    else:
        print("\nYou wanted to calculate your wealth, please enter 'yes' or 'no'")
