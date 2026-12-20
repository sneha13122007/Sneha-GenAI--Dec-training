
# Online Shopping Discount Eligibility

# Accept order amount
amount = float(input("Enter order amount: "))

# Accept membership status
membership = input("Are you a member? (yes/no): ")

# Convert membership input to lowercase
membership = membership.strip().lower()

# Validate order amount
if amount < 0 or amount > 100000:
    print("Invalid Order Amount!")

elif membership != "yes" and membership != "no":
    print("Invalid Membership Status!")

else:
    # Initially no discount
    discount_percentage = 0

    # Check discount eligibility
    if amount >= 5000:
        discount_percentage = 15

    elif amount >= 2000 and amount < 5000 and membership == "yes":
        discount_percentage = 10

    else:
        discount_percentage = 0

    # Calculate discount and final amount
    discount_amount = amount * discount_percentage / 100

    final_amount = amount - discount_amount

    # Display results
    print("Original Amount: ₹", amount)
    print("Discount Percentage:", discount_percentage, "%")
    print("Discount Amount: ₹", discount_amount)
    print("Final Payable Amount: ₹", final_amount)

    if discount_percentage > 0:
        print("Eligibility Status: Eligible for discount")
    else:
        print("Eligibility Status: Not eligible for discount")
