feet= int(input("Enter feet:"))
inches= int(input('Enter inches:'))

total_inches =(feet * 12)+ inches
total_cm = total_inches* 2.54
total_Meter = total_cm/ 100

print("Meter=",total_Meter)
print("centimeter =", total_inches)