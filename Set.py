# Set is  the collection of unordered iteams.
# Each element in the set must be unique and immutable
# Ex ->   nums= {1,2,3,4}

# let, a={1,2,2,2} it will be {1,2} Because repeated elements stored only once.

# null_set = set() empty set syntax

collection= {1,2,2,3,4,5,6,6}
print(collection)   # {1, 2, 3, 4, 5, 6}  
print(type(collection)) # <class 'set'>

print(len(collection)) # Duplicate values are not part of set, so it did not under the len()

# Methods in set
# 1> set.add()
# 2> set.remove()
# 3>set.clear()
# 4>set.pop()

a= set()
a.add(1)
a.add(2)
a.add("Hello")
a.add(("Raj",25))

# a.add({
#     "name":"Raj"  
# })  We can't use dict.. in the set


print(a)
print(a.pop())

# Most imp mathod 
# set.union(set2)
# set.intersection(set2)



# Let's try..

p={1,2,3,2,4,4,6}
q={2,3,4,5,6,7}

print(p.union(q))  #{1, 2, 3, 4, 5, 6, 7}

print(p.intersection(q))  # {2, 3, 4, 6}




 