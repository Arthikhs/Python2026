def customer_records():
    for customer_id in range(1, 4):
        yield f"Customer {customer_id}"

for customer in customer_records():
    print(customer)