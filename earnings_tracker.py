# ============================================
#   Monthly Earnings Tracker
# ============================================

import datetime

months = ["January", "February", "March", "April",
          "May", "June", "July", "August",
          "September", "October", "November", "December"]

earnings = [300, 450, 600, 380, 720, 850,
            910, 780, 1050, 920, 1100, 1300]

print("======= Monthly Earnings Tracker =======\n")

total = 0
best_month = ""
worst_month = ""
best_earning = 0
worst_earning = float("inf")

for i in range(len(months)):
    total += earnings[i]

    # Track best month
    if earnings[i] > best_earning:
        best_earning = earnings[i]
        best_month = months[i]

    # Track worst month
    if earnings[i] < worst_earning:
        worst_earning = earnings[i]
        worst_month = months[i]

    # Status for each month
    if earnings[i] >= 1000:
        status = "🔥 Amazing"
    elif earnings[i] >= 700:
        status = "✅ Good"
    elif earnings[i] >= 400:
        status = "👍 Okay"
    else:
        status = "⚠️ Low"

    print(f"{months[i]:12} : ${earnings[i]:6}  {status}")

# Summary
average = total / len(months)
above_average = [months[i] for i in range(len(months))
                 if earnings[i] > average]

print(f"\n======= Annual Summary =======\n")
print(f"Total earnings    : ${total}")
print(f"Monthly average   : ${average:.2f}")
print(f"Best month        : {best_month} (${best_earning})")
print(f"Worst month       : {worst_month} (${worst_earning})")
print(f"\nAbove average months:")
for month in above_average:
    print(f"  ✅ {month}")

# Growth calculation
growth = ((earnings[-1] - earnings[0]) / earnings[0]) * 100
print(f"\nYearly growth     : {growth:.1f}%")

if growth >= 100:
    print("🔥 Incredible growth! You doubled your income!")
elif growth >= 50:
    print("✅ Great growth this year!")
else:
    print("💡 Keep pushing — growth takes time!")


