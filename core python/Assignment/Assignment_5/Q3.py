#Accept no. of passengers from user and per ticket cost. Then accept age of each passenger and calculate total 
# amount to ticket to travel for all of them based on following condition:
# a. Children below 12 = 30% discount
# b. Senior citizen (above 59) = 50% discount
# c. Others need to pay full.



n = int(input("Enter number of passengers: "))

ticket_cost = float(input("Enter ticket price: "))

total_amount = 0

for i in range(1, n + 1):

    age = int(input("Enter age of passenger: "))

    if age < 12:
        amount = ticket_cost * 0.70

    elif age > 59:
        amount = ticket_cost * 0.50

    else:
        amount = ticket_cost

    print("Passenger", i, "Ticket Amount:", amount)

    total_amount = total_amount + amount

print("Total Ticket Amount:", total_amount)














         