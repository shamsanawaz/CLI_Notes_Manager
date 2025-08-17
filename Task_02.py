import json

# Step 1: Student records create karna
students = [
    {"id": 1, "name": "Ali",    "age": 20, "grade": "A"},
    {"id": 2, "name": "Sara",   "age": 19, "grade": "B"},
    {"id": 3, "name": "Ahmed",  "age": 21, "grade": "A-"}
]

# JSON file ka naam
json_filename = "students.json"

# Step 2: Save to JSON file
with open(json_filename, "w", encoding="utf-8") as f:
    json.dump(students, f, ensure_ascii=False, indent=4)

print(f"Saved {len(students)} student records to {json_filename}")

# Step 3: Reload JSON file and print data
with open(json_filename, "r", encoding="utf-8") as f:
    loaded = json.load(f)

print("\nLoaded student records:")
for s in loaded:
    print(f"ID: {s['id']}  Name: {s['name']}  Age: {s['age']}  Grade: {s['grade']}")