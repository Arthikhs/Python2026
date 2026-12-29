# Creating custom exceptions
class InvalidAmountError(Exception):
    pass


class InsufficientBalanceError(Exception):
    pass


try:
    amount = float(input("Enter transfer amount: "))
    balance = 10000

    if amount <= 0:
        raise InvalidAmountError("Amount must be greater than zero")

    if amount > balance:
        raise InsufficientBalanceError("Insufficient balance")

    balance = balance - amount

    print("Money transferred successfully")
    print("Remaining balance:", balance)

except InvalidAmountError as e:
    print("Invalid amount:", e)

except InsufficientBalanceError as e:
    print("Transaction failed:", e)

except ValueError:
    print("Please enter a valid number")

except Exception as e:
    print("Something went wrong:", e)

finally:
    print("Transaction process completed")