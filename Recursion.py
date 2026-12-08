# Recursion in Python is a programming technique in which a function calls
# itself repeatedly to solve a problem until a specific condition is met.

# In simple words: When a function calls itself, it is called recursion.


# def function_name():
#     if condition:
#         return
#     function_name()

# function_name()


def  show(n):
    if(n==0):
        return
    print(n)
    show(n-1)

show(6) #6,5,4,3,2,1



#Factorial   in Recu

def fact(n):
    if(n==0 or n==1):
        return 1
    else:
        return n*fact(n-1)

print(fact(5))


#Wap recursive, to calculate the sum of n number
#total=0
def sum(n):
    if(n==0):
        return 0
    return n+sum(n-1)
result= sum(4)
print(result)


# WAP to print all elements of a list using recursion

def list(li,index):
    if(index==len(li)):
        return
    print(li[index])
    list(li,index+1)

my_list=[1,2,3,4,5,6,7,8,9]
list(my_list,0)

