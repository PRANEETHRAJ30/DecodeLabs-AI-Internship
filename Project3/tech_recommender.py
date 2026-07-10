print("=" * 60)
print("        AI TECH STACK RECOMMENDATION SYSTEM")
print("=" * 60)

jobs = {
    "Data Scientist": [
        "python",
        "sql",
        "machine learning",
        "statistics",
        "data analysis"
    ],

    "Machine Learning Engineer": [
        "python",
        "machine learning",
        "deep learning",
        "tensorflow",
        "pytorch"
    ],

    "Backend Developer": [
        "python",
        "java",
        "api",
        "sql",
        "django"
    ],

    "Full Stack Developer": [
        "html",
        "css",
        "javascript",
        "react",
        "nodejs"
    ],

    "DevOps Engineer": [
        "docker",
        "kubernetes",
        "linux",
        "aws",
        "git"
    ],

    "Cloud Engineer": [
        "aws",
        "azure",
        "cloud",
        "linux",
        "docker"
    ],

    "AI Engineer": [
        "python",
        "machine learning",
        "deep learning",
        "nlp",
        "computer vision"
    ],

    "Cyber Security Analyst": [
        "networking",
        "linux",
        "python",
        "security",
        "ethical hacking"
    ]
}

print("\nEnter your skills.")
print("Example: Python, SQL, Machine Learning\n")

user_skills = []

for i in range(1, 4):
    skill = input(f"Skill {i}: ").lower().strip()
    user_skills.append(skill)

print("\nYour Skills:", user_skills)

recommendations = []

for role, required_skills in jobs.items():

    matched = 0

    for skill in user_skills:
        if skill in required_skills:
            matched += 1

    percentage = (matched / len(user_skills)) * 100

    recommendations.append((role, percentage, matched))

recommendations.sort(key=lambda x: x[1], reverse=True)

print("\n")
print("=" * 60)
print("Top Career Recommendations")
print("=" * 60)

for i in range(3):

    role, percentage, matched = recommendations[i]

    print(f"\n{i+1}. {role}")
    print(f"   Match Score : {percentage:.0f}%")
    print(f"   Skills Matched : {matched}/{len(user_skills)}")

print("\n")
print("=" * 60)
print("Thank you for using the AI Recommendation System!")
print("=" * 60)