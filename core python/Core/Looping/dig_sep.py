# num= 372

# while(num>0):
#     d= num %10
#     print('d:',d)
#     num = num // 10
#     print('num:',num)

#1. sum of digit
num= 372
sum=0
while (num > 0):
    d= num % 10
    sum += d
    num=num // 10
print('sum:',sum)