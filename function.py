# A function in programming is a reusable block of code designed to perform a specific task. Instead of writing the same logic repeatedly, you define a
# function once with a name and 
# call it whenever you need that behavior.


def sum(a,b):   # Function definition
 s= a+b
 return s


print(sum(2,2))    #Function calls, (argument)


def sub(a,b):
 s=a-b
 return s

print(sub(2,2))
  

#   Function has 2 types One is built - in function:- 
# That has already built through python Ex:- Len(),type()
# other one is user- defined function that we create as our needs.
# ex:- def sum(a,b), def sub(a,b).


list= ["Kolkata", "Balagarh","Jirat"]
name=["Raj","Ranak","Ayan"]

def print_len(list):
 print(len(list))


print_len(list)
print_len(name)

def print_len(list):
 for iteam in list:
  print(iteam, end=" ")


print_len(list)
print_len(name)


# wap take input if number is odd then returnd odd, if not return even

def odd_even(n):
 if n%2!=0:
  return "Odd"
 else:
  return "Even"


n=int(input("Enter a number"))

print(odd_even(n))
 