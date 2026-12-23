cp= float(input('Enter cost price: '))
sp= float(input('Enter selling price:'))

if sp > cp:  
    profit= sp-cp
    print('profit=',profit)
elif cp>sp:
    loss = cp-sp
    print('loss=', loss)
else:
    print('no profit, no loss' )        