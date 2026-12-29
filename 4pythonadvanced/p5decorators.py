def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before execution")

        result = func(*args, **kwargs)

        print("After execution")
        return result

    return wrapper


@my_decorator
def add(a, b):
    return a + b


print("Result:", add(10, 20))