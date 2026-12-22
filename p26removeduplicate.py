numbers = [10, 20, 10, 30, 20, 40]

result = list(set(numbers))

print(result)

numbers = [10, 20, 10, 30, 20, 40]

result = []

for num in numbers:
    if num not in result:
        result.append(num)

print(result)


numbers = [10, 20, 10, 30, 20, 40]

result = list(dict.fromkeys(numbers))

print(result)