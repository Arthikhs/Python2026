dict1 = {"name": "Arthik", "age": 22}
dict2 = {"course": "Java", "city": "Bangalore"}

dict1.update(dict2)

print(dict1)

dict1 = {"name": "Arthik", "age": 22}
dict2 = {"course": "Java", "city": "Bangalore"}

result = {**dict1, **dict2}

print(result)

dict1 = {"name": "Arthik", "age": 22}
dict2 = {"course": "Java", "city": "Bangalore"}

result = dict1 | dict2

print(result)