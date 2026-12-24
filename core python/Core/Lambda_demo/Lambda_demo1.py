# add= lambda num1, num2: num1 +num2
# res = add(10,20)
# print(res)

# WAP to calculate simple interest using lambda function

simple_interest = lambda p, r, t: (p * r * t) / 100

# User kadun input ghenyasathi
p = float(input("Enter Principal amount (P): "))
r = float(input("Enter Rate of interest (R): "))
t = float(input("Enter Time in years (T): "))

si = simple_interest(p, r, t)

print("Simple Interest is:", si)
 