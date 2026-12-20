
skills = ["Python", "RAG", "LangChain", "FastAPI", "SQL"]

# Example 1: Get all skills in uppercase
uppercase_skills = [skill.upper() for skill in skills]
print("Uppercase:", uppercase_skills)

# Example 2: Get skills containing the letter 'a'
filtered_skills = [
    skill for skill in skills if "a" in skill.lower()
]
print("Filtered:", filtered_skills)

# Example 3: Get the length of each skill
skill_lengths = [len(skill) for skill in skills]
print("Lengths:", skill_lengths)
