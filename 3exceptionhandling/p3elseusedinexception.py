try:
    a = 10
    b = 0

    result = a / b
    print(result)

except ZeroDivisionError:
    print("Cannot divide by zero")

else:
    print("Success")

finally:
    print("Program completed")