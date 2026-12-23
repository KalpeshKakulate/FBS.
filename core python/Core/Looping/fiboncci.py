n= int(input(' hoe many fibonacci number you want:'))
a=-1
b= 1
for i in range(n):
    c = a+b
    print(c)
    a=b
    b=c