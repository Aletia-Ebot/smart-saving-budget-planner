# ===========================================
# Smart Saving & Budget Planner 
# ===========================================
# --- PHASE 1: Income collection - this phase is responsible for collecting the user's monthy income usimg the input() object.


# Captures the user's input
user_input = input("\nWhat is Your Monthly Income (FCFA): ")

# Clean both comma and space so that python can safely parse the string into a number. Without both .replace() methods, Python will fail you parse the income into if entered with comma(,) or space respectively to a valid number which is needed.
clean_input = user_input.replace(",", "").replace(" ", "")

# Convert the cleaned string into a whole integer
monthly_income = int(clean_input)                                            

# Display the validated input back to the user with automatic comma formatting
#print(f"Your Monthly Income is: {monthly_income:,} FCFA")


# WHAT WAS int() datatype used? 
# I AM CAMEROONIAN and my currenncy is FCFA, so:
    # FCFA does not use fractional units in normal daily budgeting.
    # Savings and expenses will be whole numbers.
    # Reports will look cleaner.