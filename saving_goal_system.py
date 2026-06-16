# ==========================================
# Smart Saving & Budget Planner
# =========================================
# --- Phase 4: Saving Goal System: this phase is responsible for taking info on what the 
    # user is saving their money for. How much each goal cost, 
    # total amount needed, and how long they will save given their recommended saving in order to achieve their goal

import expense_analysis  # We need to access monthly income and monthly saivings, so we import the expense analysis where they were implemented.
import math # We want to avoid decimal time, like 7.1 month is resonably 8 months when it comes to savings


saving_goals = []       # List holder all saving goals. Initially the user hasn't entered any saving goal, so the list is empty
saving_goal_total = 0    # Initially the user hasn't saved anything so saving_goal_total is 0
monthly_income = expense_analysis.monthly_earnings   # assign monthly earnigs fron expense_analysis.py to monthly_income
saving_amount = expense_analysis.recommended_savings  # assign recommended savings amount from expense_analysis.py to saving_amount

while True:             # Keep asking the user for their goals until 'done' is entered to stop
    user_goal = input("\nWhat are you saving for?(e.g. car) ")
    if user_goal == 'done':    # if the user entere 'done' the program stops asking them to enter their goals
        break
    goal_amount = input("Target Amount: ")
    saving_goal = {               # collect and save user's goals in name-amount pair. This will later be saved into the list , saving_goals
        "name": user_goal.capitalize(),
        "amount": int(goal_amount)
    }
    print("Enter 'done' if you've exhausted your saving goals, otherwise please continue.")
    
    saving_goals.append(saving_goal)   # Each time the user enter their goal and it's amount, add it to the saving_goals list.
    saving_goal_total += saving_goal["amount"] # Total amount need for the user's goals
    
    length_of_savings =(saving_goal_total * 1)/saving_amount   # 1 because the recommended saving is monthly, i.e., 1 month = saving_amount, how long will it take to achieve saving_goal_total? That's the mathematics behind this
    total_length_for_saving = math.ceil(length_of_savings)  # Total length of time needed for the user to achieve their goals. Always round up e.g.,  6.2 months to 7 months

print(f"\nYour Saving Goal Amount is: {saving_goal_total:,} FCFA")
print(f"\nIf:\n--> Your monthly income is: {monthly_income:,} FCFA")
print(f"--> Your Monthly Saving is: {saving_amount:,} FCFA\n")
print(
    f"Therefore,\nYou need to cosistently save {saving_amount:,} FCFA",
    f"for {total_length_for_saving} months to achive you Saving Goal.\n"
    
    )