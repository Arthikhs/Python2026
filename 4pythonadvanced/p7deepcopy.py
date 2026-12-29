import copy

original = [[10, 20], [30, 40]]

deep = copy.deepcopy(original)

deep[0][0] = 100

print("Original:", original)
print("Deep:", deep)