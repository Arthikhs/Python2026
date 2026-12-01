student = {
    "name": "Arthik",
    "age": 22,
    "course": "Python"
}

# Access value
print(student["name"])

# Get value safely
print(student.get("age"))

# Get all keys
print(student.keys())

# Get all values
print(student.values())

# Get all key-value pairs
print(student.items())