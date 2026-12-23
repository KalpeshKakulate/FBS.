#Check whether a number is Armstrong Number
n = int(input("Enter a number: "))
temp = n
digits = len(str(n))
total = 0

while temp > 0:
    digit = temp % 10
    total = total + digit ** digits
    temp = temp // 10

if n >= 0 and total == n:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")