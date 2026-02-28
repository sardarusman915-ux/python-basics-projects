# ============================================
#   String Operations
# ============================================

name = "Usman Asghar"
city = "Lahore"
goal = "I want to master AI and earn through freelancing"

print("======= String Operations =======\n")

# Basic operations
print(f"Name             : {name}")
print(f"Uppercase        : {name.upper()}")
print(f"Lowercase        : {name.lower()}")
print(f"Name length      : {len(name)} characters")

# f-string sentence
sentence = f"My name is {name} and I live in {city}"
print(f"\nSentence: {sentence}")

# Split into words
words = sentence.split()
print(f"Words    : {words}")
print(f"Word count: {len(words)}")

# Check if something is inside
print(f"\n'Lahore' in sentence : {'Lahore' in sentence}")
print(f"'Karachi' in sentence: {'Karachi' in sentence}")

# Replace
new_goal = goal.replace("freelancing", "building AI products")
print(f"\nOriginal goal: {goal}")
print(f"New goal     : {new_goal}")

# Strip
messy = "   Hello World   "
print(f"\nMessy  : '{messy}'")
print(f"Cleaned: '{messy.strip()}'")

# Slicing
print(f"\nFirst letter of name : {name[0]}")
print(f"Last letter of name  : {name[-1]}")
print(f"First 5 characters   : {name[:5]}")