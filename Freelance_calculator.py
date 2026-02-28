# ============================================
#   Freelance Rate Calculator
# ============================================

print("======= Freelance Income Calculator =======\n")

name = input("Enter your name: ")
projects_per_month = int(input("How many projects per month: "))
charge_per_project = float(input("How much per project ($): "))

# Calculate income
monthly_income = projects_per_month * charge_per_project
yearly_income = monthly_income * 12
daily_income = monthly_income / 30
weekly_income = monthly_income / 4

print(f"\n======= Income Report for {name} =======\n")
print(f"Projects per month : {projects_per_month}")
print(f"Charge per project : ${charge_per_project:.2f}")
print(f"\nDaily income       : ${daily_income:.2f}")
print(f"Weekly income      : ${weekly_income:.2f}")
print(f"Monthly income     : ${monthly_income:.2f}")
print(f"Yearly income      : ${yearly_income:.2f}")

# Goal checker
print("\n======= Income Goals =======\n")

if monthly_income >= 1000:
    print("🔥 Amazing! You'll earn $1000+ per month!")
elif monthly_income >= 500:
    print("✅ Great! You'll earn $500+ per month!")
elif monthly_income >= 200:
    print("👍 Good start! Increase projects or rates to earn more!")
else:
    print("💡 Consider increasing your rates or taking more projects!")

# How many projects to reach $1000/month
projects_needed = 1000 / charge_per_project
print(f"\nTo earn $1000/month at ${charge_per_project}/project")
print(f"You need: {projects_needed:.0f} projects per month!")

print(f"\nKeep grinding {name}, you've got this! 💪")