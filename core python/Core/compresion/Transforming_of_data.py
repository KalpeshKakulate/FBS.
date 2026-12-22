# li=[3,4,5,1,2]
# print(li)
# newlist=[a**2 for a in li]
# print(newlist)

# newli=[]
# for i in li:
#     newli.append(i+20)
# print(newli)
    
# newli=[a=20 for a in li]:
# print(newli)

# li=[1,2,3,4,5,6,7,8,9,10]
# li1=[]
# for i in li:
#     li1.append(i**3)
# print(li1)


# li=[i**3 for i in range(1,11)]
# print(li)


# li=[12,1,17,11,22]
# li1=[]
# for i in li:
#     if i%2!=0:
#         li1.append(i*i)
# print(li1)

li=[12,1,17,11,22]
newli=[i*i for i in li if i%2!=0]
print(newli)


li=[2,4,17,19,21,6,33]