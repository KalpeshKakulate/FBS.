days = int (input("Enter total days:"))

Years = days // 365
remaining_days = days % 365

Weeks = remaining_days // 7
remaining_days = remaining_days % 7

print("Years =", Years)
print("Weeks =", Weeks)
print("Days=", remaining_days)