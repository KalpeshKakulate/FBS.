import math
a= float(input("enter a:"))
b= float(input("enter a:"))
c= float(input("enter a:"))
D= b **2 - 4 *a*c

if D > 0:
    Root1 =(-b + math.sqrt(D)) / (2*a)
    Root2 = (-b- math.sqrt(D)) / (2*a)

    print("Root 1 =",Root1)
    print("Root 2 =", Root1)

elif D ==0:
     root = -b / (2 *a)
     print("Both root are =",root)
else:
     print("Root are complex")
