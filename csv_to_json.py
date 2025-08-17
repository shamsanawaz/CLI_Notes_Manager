# csv_to_json.py
import csv
import json

csv_file = "students.csv"
json_file = "students.json"

# Read CSV and convert
with open(csv_file, mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    data = list(reader)

# Save to JSON
with open(json_file, mode="w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

# Print success and show JSON content
print(f"Converted {csv_file} -> {json_file}")
print("\nJSON content:")
print(json.dumps(data, indent=4, ensure_ascii=False))