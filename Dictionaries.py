# Dictionaries:It is a collection data type that is unordered and mutuable.It consists of collection of key value pairs so each key value maps the key to its associated value.

mydict = { "name": "Max", "age" : 25, "city" : "Hyderabad"}
print(mydict)

# we can also use the dict funct to create dictionary,there we can put all key as arguments.

mydict2 = dict(name = "Hary", age = 24, city = "secunderabad") #note: here don't use " " this for keys.
print(mydict2)


# we can access the values by using keys.

value = mydict["name"] 
print(value)

value = mydict["age"] 
print(value)

# value = mydict["email"] 
# print(value) # will get an error if try to access the key which is not present in dictionary saying "keyError".


# dictionary is mutable so we can add or change after it's creation.

mydict["email"] = "bhanu@xyz.com"
print(mydict) 


value = mydict["email"] 
print(value)


# if we do the above thing again that means if key already existed, than the value will be overriden.

mydict["email"] = "nandhu@abc.com"
print(mydict) 


value = mydict["email"] 
print(value)

# to delete items we have several options.

mydict = { "name": "Max", "age" : 25, "city" : "Hyderabad"}
print(mydict)

# del
del mydict["name"]
print(mydict)

# pop
mydict.pop("age")
print(mydict)


mydict = { "name": "Max", "age" : 25, "city" : "Hyderabad"}
print(mydict)


# popitem
mydict.popitem()  # popitem ->deletes last item
print(mydict)

# when we want to check the key is presnet in our dictionary.There are 2 ways


mydict = { "name": "Max", "age" : 25, "city" : "Hyderabad"}
print(mydict)

if "name" in mydict:
    print("yes")
else:
    print("No")

if "name" in mydict:
    print(mydict["name"])

if "lastName" in mydict:
    print(mydict["lastName"])

try:
    print(mydict["name"])
except:
    print("Error")

try:
    print(mydict["lastname"])
except:
    print("Error")


# when we want to loop through a dictionary,we have different ways.

mydict = { "name": "Max", "age" : 25, "city" : "Hyderabad"}
print(mydict)

for key in mydict:
    print(key)

for key in mydict.keys():
    print(key)

for value in mydict.values():
    print(value)

for key,value in mydict.items():
    print(key,value)

# copy a dictionary

mydict = { "name": "Max", "age" : 25, "city" : "Hyderabad"}
print(mydict)


mydict_cpy = mydict
print(mydict_cpy)

# if we modify the copy,it will also modify the original copy.

mydict_cpy["lastName"] = "Vengala"
print(mydict_cpy)

print(mydict)

# if you want to make the actual copy than buitl-in copy functon can use it.

mydict = { "name": "Max", "age" : 25, "city" : "Hyderabad"}
print(mydict)

mydict_cpy = mydict.copy()


mydict_cpy["lastName"] = "Vengala"
print(mydict_cpy)

print(mydict)


# dict

mydict = {"name": "Max", "age" : 25, "city" : "Hyderabad"}
print(mydict)

mydict_cpy = dict(mydict)


mydict_cpy["lastName"] = "Vengala"
print(mydict_cpy)

print(mydict)




# to merge two dictionaries we have update method.But here actually it doen't merge two dictionaries where, here the values will be ovverridden.


my_dict = {"name" : "Max", "age" : 25, "email" : "max@xcd.com"}
my_dict2 = dict(name = "Hary", age = 24, city = "secunderabad")

my_dict.update(my_dict2)
print(my_dict)

# possible key types.
my_dict = {3:9, 6: 36, 9: 91}
print(my_dict)

# to access a value, like list as refering with index -> then we will get exception error
# value = my_dict[0]

# but you can use actual key.
value = my_dict[3]
print(value)


# we can also use a tuple as a key
my_dict = {3:9, 6: 36, 9: 91}
print(my_dict)

mytuple = (8,7)

mydict = {mytuple: 15}

print(mydict)

# we can't use a tuple as a key

my_dict = {3:9, 6: 36, 9: 91}
print(my_dict)

mytuple = [8,7] # TypeError: unhashable type: 'list' because list is mutable and can changed after it's creation and it is not hashable  and therefore can't use as a key.

mydict = {mytuple: 15}

print(mydict)



