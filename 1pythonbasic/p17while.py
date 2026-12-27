correct_password = "python123"

password = input("Enter your password: ")

while password != correct_password:
    print("Incorrect password. Try again.")
    password = input("Enter your password: ")

print("Login successful!")