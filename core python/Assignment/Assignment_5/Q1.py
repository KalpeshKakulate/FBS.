# Write a program to prompt user to enter userid and password. If ID and password is incorrect give him chance to
#  re-enter the credentials. Let him try 3 times. After that program to terminate.

userId="kalpesh"
passw="008"

for i  in range(1,4):

    uId=(input("Enter The User Name: "))
    passward=input("Enter The Passward: ")

    if uId==userId and passward==passw:
        print("Login successfully")
        break
    else:
        print("Invalid deteals")
        print(" attempts left",3-i)

else:
    print("Your ID has be Blocked!")    