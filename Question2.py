# class_A = {"Raj", "Amit", "Rahul", "Suman"}
# class_B = {"Raj", "Priya", "Amit", "Rohit"}
# Find students attending both classes.



# Find students attending only class A.



# Find all unique students.

a={"Raj","Amit","Rahul","Suman"}

b={"Raj", "Priya", "Amit", "Rohit"}

print(a.intersection(b))
print(a.difference(b))

print(a.union(b))

# output
# {'Amit', 'Raj'}
# {'Rahul', 'Suman'}
# {'Suman', 'Priya', 'Amit', 'Raj', 'Rahul', 'Rohit'}



# remove Common Elements

A = {10, 20, 30, 40, 50}
B = {30, 40}

A = A.difference(B)

print(A)  # {50, 10, 20}

