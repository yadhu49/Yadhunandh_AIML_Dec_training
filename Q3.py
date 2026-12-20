# Question 3: Online Shopping Discount Eligibility
# Rules:
#   - Amount below 0 or above 100000 is invalid.
#   - Amount >= 5000: 15% discount.
#   - Amount >= 2000 and < 5000, member: 10% discount.
#   - All other orders: no discount.

order_amount = float(input("Enter the order amount (₹): "))
membership_input = input("Are you a member? (yes/no): ")

# Handle membership input without case sensitivity.
is_member = membership_input.strip().lower() == "yes"

if order_amount < 0 or order_amount > 100000:
    print("Invalid order amount: it must be between ₹0 and ₹1,00,000.")
else:
    if order_amount >= 5000:
        discount_percent = 15
    elif order_amount >= 2000 and is_member:
        discount_percent = 10
    else:
        discount_percent = 0

    discount_amount = order_amount * discount_percent / 100
    final_amount = order_amount - discount_amount

    if discount_percent > 0:
        eligibility = "Eligible for discount"
    else:
        eligibility = "Not eligible for discount"

    print(f"Original amount: ₹{order_amount:.2f}")
    print(f"Discount percentage: {discount_percent}%")
    print(f"Discount amount: ₹{discount_amount:.2f}")
    print(f"Final payable amount: ₹{final_amount:.2f}")
    print("Eligibility status:", eligibility)
