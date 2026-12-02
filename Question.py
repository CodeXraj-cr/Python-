# Given an integer, x, perform the following conditional actions:

# If x  is odd, print Weird
# If x is even and in the inclusive range of  to , print Not Weird
# If x is even and in the inclusive range of  to , print Weird
# If x is even and greater than , print Not Weird
# question link : https://www.hackerrank.com/challenges/py-if-else/problem?isFullScreen=true


x = int(input("Enter a Number: "))

if x % 2 != 0:
    print("Weird")

elif x % 2 == 0 and 2 <= x <= 5:
    print("Not Weird")

elif x % 2 == 0 and 6 <= x <= 20:
    print("Weird")

elif x % 2 == 0 and x > 20:
    print("Not Weird")

