print("Grade System")

marks= float(input("Enter Marks:"))


if(marks>=90):
    grade="A"
elif(marks>=70):
    grade="B"
elif(marks>=50):
    grade="C"
else:
    grade="F"



print("Your Grade is:",grade)