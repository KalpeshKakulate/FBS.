P = float(input("Enter Principal:"))
T = float(input("Enter Time:"))        
R = float(input("Enter rate: "))
A = P *(1 + R / 100) ** T 
CI = A - P
print("Compound Interest =", CI)