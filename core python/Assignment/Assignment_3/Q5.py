a=int(input('Enter first side of tringle:'))
b=int(input('Enter second side of tringle:'))
c=int(input('Enter third side of tringle:'))
if a <=0 or b<=0 or c<=0:
    print('invalid tringle')
elif a+ b <= c or a+b<=b or b+ c<= 0:
    print('invalid tringle')

elif a== b and b==c:
    print('Equlateral tringle')
elif a==b or b==c or a==c:
    print('Isoseles tringle')
else:
    print('Scalen tringle')    