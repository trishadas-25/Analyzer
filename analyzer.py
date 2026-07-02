import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
filename = input("Enter CSV file name: ")

try:
    df = pd.read_csv(filename)
except FileNotFoundError:
    print("Error: File not found!")
    print("Please check the file name and try again.")
    exit()

# Theme keywords
themes = {
    "Delivery": ["delivery", "late", "tracking"],
    "Payment": ["payment", "refund"],
    "UI": ["ui", "reorder"],
    "Support": ["support", "service"],
}

# Feature Suggestions
feature_suggestions = {
    "Delivery": "Improve live order tracking and optimize delivery routes.",
    "Payment": "Introduce a payment retry system and support more payment methods.",
    "UI": "Redesign navigation and add a quick reorder button.",
    "Support": "Provide 24/7 live chat support with faster response times.",
    "Other": "Collect more feedback to better understand user concerns."
}

# Sentiment keywords
positive_words = [
    "great", "amazing", "good", "excellent",
    "love", "easy", "quick", "polite", "best"
]

negative_words = [
    "late", "failed", "crash", "confusing",
    "refund", "problem", "bad", "slow", "issue"
]

# Function to detect theme
def find_theme(review):
    review = review.lower()

    for theme, keywords in themes.items():
        for word in keywords:
            if word in review:
                return theme

    return "Other"

# Function to detect sentiment
def find_sentiment(review):
    review = review.lower()

    positive = sum(word in review for word in positive_words)
    negative = sum(word in review for word in negative_words)

    if positive > negative:
        return "Positive"
    elif negative > positive:
        return "Negative"
    else:
        return "Neutral"

# Create Theme and Sentiment columns
df["Theme"] = df["Review"].apply(find_theme)
df["Sentiment"] = df["Review"].apply(find_sentiment)

# Count themes and sentiments
theme_count = df["Theme"].value_counts()
sentiment_count = df["Sentiment"].value_counts()

print("Product Feedback Analyzer")
print("-" * 30)

print("\nTheme Counts")
print("-" * 30)
print(theme_count)

print("\nSentiment Analysis")
print("-" * 30)
print(sentiment_count)

print("\nTop 3 Pain Points")
print("-" * 30)

top3 = theme_count.head(3)

for i, (theme, count) in enumerate(top3.items(), start=1):
    print(f"{i}. {theme} ({count} mentions)")
    print(f"Suggested Feature: {feature_suggestions[theme]}")
    print()

# Bar Chart
theme_count.plot(kind="bar")

plt.title("Product Feedback Analysis")
plt.xlabel("Theme")
plt.ylabel("Number of Reviews")

plt.tight_layout()
plt.savefig("theme_count.png")
plt.show()

# Pie Chart
plt.figure(figsize=(6, 6))

theme_count.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Theme Distribution")
plt.ylabel("")

plt.tight_layout()
plt.savefig("theme_distribution.png")
plt.show()

# Generate report
with open("report.txt", "w") as file:
    file.write("PRODUCT FEEDBACK ANALYSIS\n")
    file.write("=" * 35 + "\n\n")

    file.write("Theme Counts\n")
    file.write("-" * 20 + "\n")

    for theme, count in theme_count.items():
        file.write(f"{theme}: {count}\n")

    file.write("\nSentiment Analysis\n")
    file.write("-" * 20 + "\n")

    for sentiment, count in sentiment_count.items():
        file.write(f"{sentiment}: {count}\n")

    file.write("\nTop 3 Pain Points\n")
    file.write("-" * 20 + "\n")

    for theme, count in top3.items():
        file.write(f"{theme}: {count} mentions\n")
        file.write(f"Suggested Feature: {feature_suggestions[theme]}\n\n")

print("\nReport saved as report.txt")
print("Bar chart saved as theme_count.png")
print("Pie chart saved as theme_distribution.png")