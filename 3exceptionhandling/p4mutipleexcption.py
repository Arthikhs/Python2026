try:
    amount = float(input("Enter transfer amount: "))
    balance = 10000

    if amount <= 0:
        raise ValueError("Amount must be greater than zero")

    if amount > balance:
        raise ValueError("Insufficient balance")

    balance = balance - amount

    print("Money transferred successfully")
    print("Remaining balance:", balance)

except ValueError as e:
    print("Invalid transaction:", e)

except TypeError:
    print("Invalid data type")

except Exception as e:
    print("Something went wrong:", e)

finally:
    print("Transaction process completed")