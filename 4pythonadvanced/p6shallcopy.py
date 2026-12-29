import copy

original = [[10, 20], [30, 40]]

shallow = copy.copy(original)

shallow[0][0] = 100

print("Original:", original)
print("Shallow:", shallow)