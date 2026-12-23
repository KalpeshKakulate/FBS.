
total = 0

for i in range(5):
    age = int(input("Enter your age: "))
    ticket_amount = float(input("Enter ticket amount: "))

    if age < 12:
        discount = ticket_amount * 30 / 100

    elif age > 59:
        discount = ticket_amount * 50 / 100

    else:
        discount = 0

    final_amount = ticket_amount - discount
    total = total + final_amount

    print("Final Ticket Amount =", final_amount)

print("Total Ticket Amount =", total)
