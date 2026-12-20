# Python Data Types

name = "Amit"
age = 27
experience = 4.0
is_ai_engineer = True

print(type(name))
print(type(age))
print(type(experience))
print(type(is_ai_engineer))


# Python Collections

skills = ["Python", "RAG", "LangChain"]
coordinates = (10, 20)

employee = {
    "name": "Amit",
    "role": "AI Engineer"
}

unique_skills = {"Python", "RAG", "Python"}

print(skills)
print(coordinates)
print(employee)
print(unique_skills)


# List operations
skills.append("FastAPI")
print("Updated skills:", skills)

# Dictionary access
print("Employee name:", employee["name"])

# Dictionary update
employee["experience"] = 4
print("Updated employee:", employee)

# Set operations
unique_skills.add("LangChain")
print("Updated unique skills:", unique_skills)


skills = ["Python", "RAG", "LangChain", "FastAPI"]

# Get skills containing the letter 'a'
filtered_skills = [skill for skill in skills if "a" in skill.lower()]

print(filtered_skills)


documents = ["doc1.pdf", "doc2.pdf", "doc3.pdf"]

document_ids = {
    index: document
    for index, document in enumerate(documents, start=1)
}

print(document_ids)