# 1) Create input data (student_data)
student_data = {
    "id1": {"name": "Asha", "class": "10", "subject_integration": "Science"},
    "id2": {"name": "Rahul", "class": "10", "subject_integration": "Math"},
    "id3": {"name": "Asha", "class": "10", "subject_integration": "Science"},  # duplicate
    "id4": {"name": "Meena", "class": "9", "subject_integration": "English"},
    "id5": {"name": "Rahul", "class": "10", "subject_integration": "Math"}     # duplicate
}

# 2) Create result storage
result = {}
seen_keys = []

# 3) Traverse each student entry
for student_id, details in student_data.items():
    
    # 4) Create unique key
    unique_key = (
        details["name"],
        details["class"],
        details["subject_integration"]
    )
    
    # 5) Check duplicates
    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id] = details

# 6) Print unique student data
for student_id, details in result.items():
    print(student_id, ":", details)