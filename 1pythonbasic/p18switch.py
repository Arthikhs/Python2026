""""match expression:
    case value1:
        statements
    case value2:
        statements
    case _:
        statements"""
choice = 2

match choice:
    case 1:
        print("Java")
    case 2:
        print("Python")
    case 3:
        print("JavaScript")
    case _:
        print("Invalid choice")