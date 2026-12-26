# Tuples : Tuple is a collection data type that is ordered and immutable.it is similar to a list with a main difference to the tuple is can't be changed after its creation.A tuple is often used for objects that belongs together.

myTuple = ("Max",28,"Boston")
print(myTuple)

# parenthesis are optional.

myTuple = "Max",28,"Boston"
print(myTuple)

myTuple = ("Max") #string but not a tuple.
print(type(myTuple))


myTuple = ("Max",) # tuple but not a string.
print(type(myTuple))

#we can also use the built in tuple function to create a tuple from an iterable.
myTuple = tuple(["Max",28,"Boston"])
print(myTuple)

# if we want to access an elements from tuple we can do that by reffering to index.

myTuple = tuple(["Max",28,"Boston"])
print(myTuple)

item = myTuple[2]
print(item)


item = myTuple[1]
print(item)

# will get an error if we use out of range index.

# item = myTuple[4]
# print(item) # IndexError: tuple index out of range

# we can also use negative index to  access elements.
# -1 refers to the very last element.
item = myTuple[-1]
print(item)

# item = myTuple[-4]
# print(item) #IndexError: tuple index out of range.

# if we want to change the elements inside our tuple like with Lists.It is not possible since tuple is immutable.
# myTuple[0] = "Bhanu"  #TypeError: 'tuple' object does not support item assignment

# iterable over tuple with for loop
for i in myTuple:
    print(i)

if "Max" in myTuple:
    print("yes")
else:
    print("No")


if "Bhanu" in myTuple:
    print("yes")
else:
    print("No")

# Methods in Tuple

first_tuple = ('a','p','p','l','e')
print(first_tuple)


# len
print(len(first_tuple))



# count
print(first_tuple.count('p'))

print(first_tuple.count('l'))

print(first_tuple.count('v'))


# index
print(first_tuple.index('p'))


print(first_tuple.index('l'))

# print(first_tuple.index('b'))


# we can also convert a tuple into a list  and vice-versa with list and tuple fuction.

my_tuple =  ('a','p','p','l','e')

my_list = list(my_tuple)
print(my_list)

my_tuple1 = tuple(my_list)
print(my_tuple1)

# slicing with tuple:

a = (1,2,3,4,5,6,7,8,9)

#slicing
b = a[2:5]
print(b)



b = a[:5]
print(b)

b = a[2:]
print(b)

b = a[::2]
print(b)

b = a[::-1]
print(b)

# unpacking

my_tuple = "Max", 28, "Boston"

name,age,city = my_tuple

print(name)
print(age)
print(city)

# my_tuple = "Max", 28, "Boston"

# name,age = my_tuple #will get an error since not packed.ValueError: too many values to unpack (expected 2)

# print(name)
# print(age)
# print(city)


# inorder to deal with above error we can unpack multiple values with * symbol. 
my_tuple = (0,1,2,3,4)

i1,*i2,i3 = my_tuple

print(i1)
print(i2)
print(i3)


print(i2)


# Because of a  Tuple is immutable and python can make some internal optimizations and thus working with tuple can be  more efficient some times especially working with large data.

import sys


my_list = [0,1,2,"hello",True]
my_tuple = (0,1,2,"hello",True)

print(sys.getsizeof(my_list),"bytes")
print(sys.getsizeof(my_tuple),"bytes")


import timeit


print(timeit.timeit(stmt="[1,2,3,4,5,6,7]",number=10000000))
print(timeit.timeit(stmt="(1,2,3,4,5,6,7)",number=10000000))



