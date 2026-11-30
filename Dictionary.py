# # Dictionary is used to store data in KEY:VALUE  pair
#    Ex: key:value. 
#    "name":"Raj"


info={

    "Name":"Raj",
    "Course":"BCA",
    "Sem":"3rd",
    "Age":19,
    "Marks":[20,19,25]

}
print(info)

#Nested Dict.

student={
    "Name":"Raj",
    "Marks":{
        "Math":87,
         "Chemistry":77
    }
}

print(student)  #{'Name': 'Raj', 'Marks': {'Math': 87, 'Chemistry': 77}}
print(student["Marks"])  #{'Math': 87, 'Chemistry': 77}
print(student["Marks"]["Math"])  #87





# Method of Dict.

#1st..
#  #MyDict.keys()-> Returns all keys



print(student.keys())  # dict_keys(['Name', 'Marks'])
print(list(student.keys()))  #['Name', 'Marks']
print(len(student.keys())) # 2

print(len(student.values())) #2

# 2nd is MyDict.items()-> Returns all (key,val) pairs as tuples
# 3rd is MyDict.get("Key")-> Returns the key according to value 
# 4th is MyDict.update(newDict)-> Insert the specifield iteam to the dict..

print(student.items()) 
paris = list(student.items())

print(paris[1])

new_dict = {
    "City": "Kolkata"
}
student.update(new_dict)

print(student)




'''
A dictionary (dict) in Python is a mutable collection of key-value pairs. Each key maps to a value, 
allowing fast lookups, updates, and deletions by key rather than by numeric index.

Key-Value Mapping: Data is stored as key: value pairs (for example,
 {"name": "Ada", "role": "engineer"}), making data self-describing and easy to read.

 
'''


