#WAP to check if given  number is prime number or not
n= int (input('Enter number:'))
if n <=0:
    print('not prime number' )
else:
    for i in range(2,n):
        if n % i ==0:
            print('Not Prime number')   
            break
    else:
        print('number is prime')     