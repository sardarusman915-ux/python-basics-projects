# ============================================
#   Variables Practice
# ============================================

# Personal info
name = "Usman Asghar"
age = 20
city = "Lahore"
country = "Pakistan"
is_learning_ai = True
daily_study_hours = 1.5

# Print personal info
print("======= Personal Info =======\n")
print(f"Name    : {name}")
print(f"Age     : {age}")
print(f"City    : {city}")
print(f"Country : {country}")
print(f"Learning AI: {is_learning_ai}")
print(f"Daily study hours: {daily_study_hours}")

# Math with variables
next_year_age = age + 1
hours_per_week = daily_study_hours * 7
hours_per_month = daily_study_hours * 30
hours_per_year = daily_study_hours * 365

print("\n======= Study Stats =======\n")
print(f"Next year age      : {next_year_age}")
print(f"Hours per week     : {hours_per_week}")
print(f"Hours per month    : {hours_per_month}")
print(f"Hours per year     : {hours_per_year}")

# Check types
print("\n======= Data Types =======\n")
print(f"Type of name       : {type(name)}")
print(f"Type of age        : {type(age)}")
print(f"Type of study hours: {type(daily_study_hours)}")
print(f"Type of is_learning: {type(is_learning_ai)}")