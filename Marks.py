print("-------------")

print("Marks Calculator")

name= input("Enter your Name:")
print("Welcome",name,)
print(name,"Tell us your all Marks")

a= float(input("Enter your 1st subject Marks"))
b= float(input("Enter your 2nd subject Marks"))
c= float(input("Enter your 3rd subject Marks"))

total= (a+b+c)
avg= (a+b+c)/3
png= (total/300)*100

print("Total Marks is", total)
print("Average is ",avg)
print("percentage is ",png)

print("Thankyou",name)