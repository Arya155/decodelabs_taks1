# AI Recommendation System

data = {
    "AI": ["Machine Learning", "Deep Learning", "Data Science"],
    "Python": ["Django", "Flask", "Data Analysis"],
    "Cricket": ["Football", "Tennis", "Basketball"],
    "Music": ["Podcasts", "Movies", "Web Series"],
    "Cyber Security": ["Ethical Hacking", "Network Security", "Cryptography"]
}

print("===== AI RECOMMENDATION SYSTEM =====")

user_interest = input("Enter your interest: ").strip().title()

found = False

for key in data:
    if user_interest == key:
        print(f"\nBecause you like {key}, we recommend:")
        for item in data[key]:
            print("✓", item)
        found = True
        break

if not found:
    print("\nSorry! No recommendations available for this interest.")   