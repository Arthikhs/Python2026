def outer():
    count = 10
    def income():
        nonlocal count
        count = 20
    income()
    print(count)    
outer()    