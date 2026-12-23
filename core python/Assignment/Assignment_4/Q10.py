#Check whether a number is Perfect Number
n = int(input("Enter a number: "))
total = 0

for i in range(1, n):
    if n % i == 0:
        total = total + i

if n > 1 and total == n:
    print("Perfect Number")
else:
    print("Not a Perfect Number")