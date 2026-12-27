import json

student = {"name": "JP", "skills": ["Python", "AI"]}

print(student["name"])
print("--------------")

def greeting(name):
    return f"Hey {name}, good evening"

print(greeting("JP"))
print("--------------")

def introduce(student: dict) -> str:
    return f"{student["name"]} knows {', '.join(student['skills'])}"

print(introduce(student))
print(type(student))
print("--------------")

text = json.dumps(student)
print("text -->", student)
print(type(text))
print("--------------")

try:
    print(student["city"]) # Key Error -> Key not in dict
except KeyError:
    print("Key is missing!")






