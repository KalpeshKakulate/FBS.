for i in range(1,7):
    for j in range(1,6):
        if (i ==1 or i==6 or j==1 or j==5):
            print('* ',end=' ')

        else:
            print('  ',end=' ')    
    print()     


n=1
for i in range(1,5):
    for j in range(1,i+1):
        print(n,end=' ')
        n+=1
    print()           


rows=4
for i in range(rows):
    print(" " *(rows -i -1),end='')
    num=1

    for j in range(i+1):
        
        print(num ,end=' ')

        num = num * (i -j ) // (j+1)
    print()        



row=5
for i in range(row):
    for j in range(i+1): 
        print(chr(65 + j),end=' ')
    print()    


for i in range(1,6):
    for j in range(1,7-i):
        print(' ',end=' ')

    for j in range(1,i+1):
        print('*', end=' ')   

    for j in range(1,i)    :
        print('*', end=' ')
    print()    




row = 5
for i in range(row):
    print('  '*(row -i-1),end=' ')

    for j in range(2 * i + 1):
        print(j+1,end=' ')
    print()    



row = 5
for i in range(row):
    
    print('  '*(row - i - 1),end=' ')

    for j in range( 2 *i +1):
        print(chr(65 + j),end=' ')    
    print()    