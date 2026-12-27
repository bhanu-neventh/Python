# set is a collection data type that is mutable,unordered,it does not allows duplicate elements.

myset = {1,2,3,4,5,1,2}
print(myset)

# we can also use the set function and use iterable here.

myset = set("Hello")
print(myset)

# if you want to create a empty set than below is not correct way to create 

myset = {}
print(type(myset))

# this is the correct to create an empty set.

myset = set()
print(type(myset))

# set is a mutable so you can change it letter.

myset = set()
myset.add(1)
myset.add(2)
myset.add(3)

myset.remove(3)

# if you are trying to use out of number array than will get an error saying keyerror.

# myset.remove(4)
print(myset)

# discard:if we are trying to access a value which is not there in an sets ,than we wont get any error


myset.discard(4) 
print(myset)

# pop() removes the arbitrary one from set
print(myset.pop())
print(myset)


myset.clear()
print(myset)

# we can iterate over our set with for loop easily.

myset = {1,2,3,4,5,1,2}

myset = set()
myset.add(1)
myset.add(2)
myset.add(3)


for i in myset:
    print(i)


if 1 in myset:
    print("yes")


# if we try to access the value which is not there in out set, than it wont print anything but it does not give error.

if 9 in myset:
    print("yes")


odds = {1,3,5,7,9}
evens = {0,2,4,6,8}
prime = {2,3,5,7}

# union will combine elements from both the sets without duplications.

u = odds.union(evens)
print(u)


# intersectionwill only take the elements that are from both the sets.
i = odds.intersection(prime)
print(i)


i = evens.intersection(prime)
print(i)


# difference of two sets : difference means it take the elements from 1st set but it removes the elements which are present in 2nd set.

setA = {1,2,3,4,5,6,7,8,9}
setB = {1,2,3,10,11,12}

diff = setA.difference(setB)
print(diff)

diff = setB.difference(setA)
print(diff)


# symmetric_difference : will return a set with all the elements from set a and set b but not the elements which are present in both the sets.

diff = setA.symmetric_difference(setB)
print(diff)

# the above methods will not modify the original sets and they can only returns a new set but we can also modify the sets.

setA = {1,2,3,4,5,6,7,8,9}
setB = {1,2,3,10,11,12}

# update ->update set by adding the elements from other set without duplication.

setA.update(setB)
print(setA)


setA = {1,2,3,4,5,6,7,8,9}
setB = {1,2,3,10,11,12}

# update_intersection : update the set by keeping the elements which are found in both the sets. 
setA.intersection_update(setB)
print(setA)


setA = {1,2,3,4,5,6,7,8,9}
setB = {1,2,3,10,11,12}

# difference_update : it removes the elements present in other sets
setA.difference_update(setB)
print(setA)


# symmetric_differece_update : update the set by keeping only the elements found in set A and set B but not the eleements found in both the sets.


setA = {1,2,3,4,5,6,7,8,9}
setB = {1,2,3,10,11,12}


setA.symmetric_difference_update(setB)
print(setA)


# supersets : all the element of first sets are also should be in second set.


setA = {1,2,3,4,5,6}
setB = {1,2,3}

print(setA.issubset(setB)) #false ; because 4,5,6 are not in second set.


print(setB.issubset(setA))




setA = {1,2,3,4,5,6}
setB = {1,2,3}
setC = {7,8}

print(setA.isdisjoint(setC)) # returns true only when both sets are null intersection.no same element.


print(setA.isdisjoint(setB))


# copying
setA = {1,2,3,4,5,6}
setB = setA

setB.add(7)
print(setB)
print(setA)


setA = {1,2,3,4,5,6}
setB = setA.copy()

setB.add(7)
print(setB)
print(setA)



setA = {1,2,3,4,5,6}
setB = setA.copy()

setB.add(7)
print(setB)
print(setA)



# copying
setA = {1,2,3,4,5,6}
setB = set(setA)



setB.add(7)
print(setB)
print(setA)

# frozen set is similar version of immutable version of normal set.


q = frozenset([1,2,3,4,5])
q.remove[1]
print(q)