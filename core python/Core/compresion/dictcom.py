#WAP to print sqre of no from 11 to 25 in follwing formate
# dic={}
# for i in range (11,26):
#      dic[i]=i*i
    
# print (dic)

dic={i:i*i for i in range (11,26) if i%2 !=0}
print(dic)