# Tuple is immutable .
#tuple refers to  () not [].

# tup=()

# print(tup)
# print(type(tup))     


# output:
# ()
# <class 'tuple'>

tup=(1,3,5,6,3)
print(tup)
print(tup[0:2])

#Some In Built - Method.
# .index(el) Return index of first Occurrence
# .count(el) Return Total Occurrence


print(tup.index(5))  # 2
print(tup.count(3))  #2


# Some Q of List and Tuples.....

# Q1>  WAP To ask the user to enter names of their 3 favorite movies & Store them in a list.

movie =[]

a= input("Enter 1st Movie name ")
b= input("Enter 2nd Movie name ")
c= input("Enter 3rd movie name ")
movie.append(a)
movie.append(b)
movie.append(c)

print(movie)










# Order: Items stay in insertion order and support position-based lookup from the start or end, as well as sub-range extraction.

# Immutability: You cannot add, remove, or replace elements after creation. If a tuple holds a changeable object inside it, that inner object can still change its own contents without changing the tuple structure itself.

# Mixed types: One tuple can store different data types together, including text, numbers, booleans, and nested sequences.

# Hashability: A tuple whose items are all unchangeable and hashable can act as a dictionary key or set member.




