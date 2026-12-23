E= int(input('Enter a English marks:'))
M= int(input('Enter a Math marks:'))
P= int(input('Enter a Python marks:'))
D= int(input('Enter a DBMS marks:'))
J= int(input('Enter a Java marks:'))
Total = E + M + P + D + J
percentage= float(Total/500)*100
print('percentage=',percentage)
if percentage >=80:
    print('first class')
elif percentage>=50:
    print('second class')
elif percentage>= 35:
    print('pass')
else:
    print('Fail')    