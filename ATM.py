print("------RBank-----")


print("WElcome To RBank")

name= input("Enter Your Name :")
print("Hello✌️",name)

print("Please Enter your card")

w= float(input("Enter Your withdrawl Amount:-"))

# Let in user's have 10000 money in their account, And his/her atm pin is 1234

pin=int(input("Enter your Pin number:-"))

if(pin==1234):
    print("Money Withdrawl done")
    Bal= 10000- w

    print("Your Current Balence :",Bal)

else:
    print("Wrong Pin")
    



