# Print even numbers from 1 to 20

for i in range(1, 21):
    if i % 2 == 0:
        print(i)


# Print odd numbers from 1 to 50

for i in range(1, 51):
    if i % 2 != 0:
        print(i)

# 4. Find the sum of numbers from 1 to 10

i=1
sum=0
for i in range(11):
    sum= sum+i


print(sum)


# . Find the factorial of a number


n = 5
fact = 1

for i in range(1, n + 1):
    fact *= i

print("Factorial:", fact)