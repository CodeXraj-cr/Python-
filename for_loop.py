# for loops are used for sequential traversal. Ex- traversing lit,string,tuples etc

list=[1,2,3,4,5]

for i in list:
    print(i)

i=0

for i in range(5):
    print(i) 

str='RajDutta'

for char in str:
    print(char)


#about range function:-
#  Range function returns a sequence of number ,

# starting from 0 by default, and increments by 1, and 

# stop before a specified number

for i in range(2,50,4): # (start,stop,step)
    print(i)