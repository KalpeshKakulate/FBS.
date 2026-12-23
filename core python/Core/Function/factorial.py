def fact(num):
    mul= 1
    for i in range(1,num +1):
        mul *= i
    return mul

n = int (input('Enter number:'))
res = fact(n)
print('factorial:',res)    