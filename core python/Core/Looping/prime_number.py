  
n= int(input('Enter number:'))
if (n>1):
    for i in range(2,n):
        if (n% i==0):
            print(f'{n} is not prime number')
            break
    else:
        print(f'{n} is prime number')
else:
    print(f'{n} is not a prime number.')        


# num = 305
# for i in range(2,num):
#     if(num % i == 0):
#         print(f'{num} is not prime number:')
#         break
    
# else:
#    print(f'{num } is a prime number')