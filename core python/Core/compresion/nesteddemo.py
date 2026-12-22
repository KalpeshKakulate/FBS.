li=[]
for i in range(1,4):
    for j in range(1,4):
        li.append([i,j])
print(li)

newlist=[[i,j] for i in range(1,4) for j in range(1,4)]
print(newlist)


# WAP to creat of vovel present in a string
s1="i am good in coding"
str="i am good in coding"
nelist=[]
for i in str:
    if i in "AEIOUaeiou":
        nelist.append(i)
print(set(nelist))        

str="i am good in coding"
nelist={i for i in str if i in "AEIOUaeiou"}
print(nelist)


li=[12,1,11,17,22]
newli=[i*i for i in li if i%2!=0]

li=[1,22,24,56,33,21]
newlist=[]
print(li)
for i in li:
    if i %2==0:
        newlist.append("Even")
    else:
        newlist.append("Odd")
print(newlist)            

li=[1,22,24,56,33,21]
newlist=["Even" if i%2==0 else "Odd" for i in li]
print(newlist)




