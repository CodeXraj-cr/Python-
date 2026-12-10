import os
# In Python, file handling 
# means creating, opening, reading, writing, and modifying files using Python code.

# file = open("filename.txt", "mode")

# Mode	Meaning
# r	Read a file
# w	Write a file (overwrites existing content)
# a	Append new content
# x	Create a new file
# r+	Read and write
# b	Binary mode
# t	Text mode (default)


f= open("Student.txt", "w")
f.write("Raj Dutta")
f.write("\n Age=19 \n Course : BCA")
f.close

f1= open("student.txt", "r")
data= f1.read()
print(data)
da= f1.readline()
print(da)

f.close()

#append

f2= open("Data.txt","a")
dataa= f2.write("Ha Ha")
f2.close()

f2= open("Data.txt","r")
da= f2.read()
print(da)
f.close()

#Another Method

with open("Student.txt", "r") as file:
    data = file.read()
    print(data)

with open("Student.txt","a") as f:
    f.write("New Data")



#Deleting 
#  We remove any file using OS and is is a module in py, we have to import is first.

#os.remove("filename.txt")

with open("Practice.txt","w") as f4:
    f4.write("Hi Everyone \n We learning File i/o \n using java \n i like programming in java")

#Waf thet replace occurrence of java with python in above file.

with open ("Practice.txt","r") as f5:
    data= f5.read()

new_data= data.replace("java", "python")
    
print(new_data)
f.close


with open("Practice.txt","r") as f6:
    data= f6.read()
    if(data.find("learning")):
        print("Yes")
    else:
        print("No")


