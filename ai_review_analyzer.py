# ============================================
#   AI Customer Review Analyzer
#   Built with Python — Stage 1 Final Project
# ============================================

# ---- Data ----
positive_words = [
    "good", "great", "amazing", "excellent", "love",
    "wonderful", "fantastic", "awesome", "perfect",
    "brilliant", "happy", "best", "superb", "nice"
]

negative_words = [
    "bad", "terrible", "awful", "horrible", "hate",
    "worst", "poor", "disappointing", "useless",
    "broken", "waste", "slow", "cheap", "ugly"
]

# Storage for session
all_results = []


# ---- Functions ----

def analyze_sentiment(review):
    review_lower = review.lower()
    positive_count = 0
    negative_count = 0

    for word in positive_words:
        if word in review_lower:
            positive_count += 1

    for word in negative_words:
        if word in review_lower:
            negative_count += 1

    if positive_count > negative_count:
        sentiment = "POSITIVE 😊"
        score = min(10, 5 + (positive_count * 2))
    elif negative_count > positive_count:
        sentiment = "NEGATIVE 😞"
        score = max(1, 5 - (negative_count * 2))
    else:
        sentiment = "NEUTRAL 😐"
        score = 5

    return sentiment, score


def save_to_file(review, sentiment, score):
    with open("review_results.txt", "a") as file:
        file.write(f"Review   : {review}\n")
        file.write(f"Sentiment: {sentiment}\n")
        file.write(f"Score    : {score}/10\n")
        file.write("-" * 50 + "\n")


def show_single_result(review, sentiment, score):
    print("\n" + "=" * 50)
    print(f"  Review   : {review}")
    print(f"  Sentiment: {sentiment}")
    print(f"  Score    : {score}/10  ", end="")

    # Visual score bar
    bar = "█" * score + "░" * (10 - score)
    print(f"[{bar}]")
    print("=" * 50)


def show_full_report():
    if len(all_results) == 0:
        print(" No reviews analyzed yet!")
        return

    print("\n" + "=" * 50)
    print("         FULL SESSION REPORT")
    print("=" * 50)

    total_score = 0
    positive_count = 0
    negative_count = 0
    neutral_count = 0

    for result in all_results:
        print(f"\n Review  : {result['review']}")
        print(f" Result  : {result['sentiment']}")
        print(f" Score   : {result['score']}/10")
        print("-" * 50)

        total_score += result["score"]

        if "POSITIVE" in result["sentiment"]:
            positive_count += 1
        elif "NEGATIVE" in result["sentiment"]:
            negative_count += 1
        else:
            neutral_count += 1

    average_score = total_score / len(all_results)

    print(f"\n STATISTICS:")
    print(f"  Total Reviews  : {len(all_results)}")
    print(f"  Positive       : {positive_count} ")
    print(f"  Negative       : {negative_count} ")
    print(f"  Neutral        : {neutral_count} ")
    print(f"  Average Score  : {average_score:.1f}/10")

    if average_score >= 7:
        print(f"\n Overall: Customers are HAPPY!")
    elif average_score >= 5:
        print(f"\n  Overall: Customer feedback is MIXED!")
    else:
        print(f"\n Overall: Customers are UNHAPPY!")

    print("=" * 50)
    print(" Full report saved to review_results.txt!")


def show_menu():
    print("\n" + "-" * 50)
    print("   1. Analyze a Review")
    print("   2. Show Full Report")
    print("   3. Quit")
    print("-" * 50)


# ---- Main Program ----

print("=" * 50)
print("    AI Customer Review Analyzer")
print("   Built with Python by", input("Enter your name: "))
print("=" * 50)

while True:
    show_menu()
    choice = input("\n  Choose option (1/2/3): ").strip()

    if choice == "1":
        review = input("\n  Enter customer review: ")

        if len(review) < 3:
            print(" Review too short! Please enter a proper review.")
            continue

        sentiment, score = analyze_sentiment(review)

        # Store result
        all_results.append({
            "review": review,
            "sentiment": sentiment,
            "score": score
        })

        # Show and save
        show_single_result(review, sentiment, score)
        save_to_file(review, sentiment, score)
        print(" Result saved to file!")

    elif choice == "2":
        show_full_report()

    elif choice == "3":
        print("\n Thanks for using AI Review Analyzer!")
        print(f" All results saved in review_results.txt")
        break

    else:
        print(" Invalid choice! Please choose 1, 2 or 3")
