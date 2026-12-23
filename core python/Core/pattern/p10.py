for i in range(1,6):
    for j in range(1,7-i):
        if j == 1 or i == 5 or j == 6-i:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

for j in range (4): 
    for colum in range(4):
        print("*", end=" ")
        if j==1:  
         print()  


         



for i in range(1,6):
    for j in range(1,i+1):
        print('*', end=' ')
    print()

for i in range(1,5):
    for j in range(1,6-i):
        print('*',end=' ')
    print()        

k=7
for i in range(1,6):
    for j in range(1,i+1):
        print('*', end=' ')

    for j in range(1,k+1):
        print(' ', end=' ')
    k-=2    

    for j in range(1,i+1):
        if(i !=5 or j !=5):
            print('*',end=' ')        
    print()    


for i in range(1,6):
    for j in range(1,7-i):
        print(' ', end=' ')

    for j in range(1,i+1):
        print('*  ',end=' ')
    print()