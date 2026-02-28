# ============================================
#   Smart Discount Calculator
# ============================================

print("======= Smart Discount Calculator =======\n")

items = int(input("How many items: "))
price = float(input("Price per item ($): "))
member = input("Are you a member? (Y/N): ").upper().strip()

total = price * items
discount = 0
reasons = []

# Item based discount
if items >= 10:
    discount += 0.20
    reasons.append("20% bulk discount (10+ items)")
elif total >= 500:
    discount += 0.15
    reasons.append("15% discount (spend over $500)")

# Member discount
if member == "Y":
    discount += 0.05
    reasons.append("5% member discount")

# Calculate final price
saved = total * discount
final_price = total - saved

print(f"\n======= Receipt =======\n")
print(f"Items bought      : {items}")
print(f"Price per item    : ${price:.2f}")
print(f"Original total    : ${total:.2f}")

if len(reasons) > 0:
    print(f"\nDiscounts applied:")
    for reason in reasons:
        print(f"  ✅ {reason}")
    print(f"\nTotal discount    : {discount * 100:.0f}%")
    print(f"You saved         : ${saved:.2f}")
else:
    print("\nNo discounts applied")

print(f"Final price       : ${final_price:.2f}")

if discount >= 0.20:
    print("\n🎉 Amazing deal! You saved a lot today!")
elif discount > 0:
    print("\n✅ Nice savings!")
else:
    print("\n💡 Buy 10+ items or become a member to get discounts!")