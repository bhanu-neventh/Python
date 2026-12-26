# Lists : List is a collection data type that is ordered,mutable and it allows duplicate elements.

myList = ["banana","apple","cherry"]
print(myList)

myList2 =list()
print(myList2)

# List allows different data types,allows duplicate items.


myList3 = [5,True,"apple","apple"]
print(myList3)

# to access an element,you do that by referring to the index.index starts from 0.

item = myList3[2]
print(item)

item = myList3[3]
print(item)

# if we access the index that is too large than error will get.IndexError: list index out of range
# item = myList3[4]
# print(item)


# we can also specify negitive index.

item = myList3[-2]
print(item)

# iteration

myList = ["banana","apple","cherry"]
print(myList)

for i in myList:
    print(i)

# check an element in our list.

if "banana" in myList:
    print("yes")
else:
    print("no")

if "grapes" in myList:
    print("yes")
else:
    print("no")


# Methods present in a List

# len()

myList = ["banana","apple","cherry"]

print(myList)
print(len(myList))

# append()

myList.append("lemon")
print(myList)

# insert()
myList.insert(1,"blueberrry")
print(myList)

# pop()
item = myList.pop()
print(item)
print(myList)

# remove()

item = myList.remove("banana")
print(item)
print(myList)

# will get an error if we access the item which is not present in a list.

# item = myList.remove("grapes")
# print(item)
# print(myList)

# clear() it will clear all the elemeents in a list.

# item = myList.clear()
# print(myList)

# reverse

item = myList.reverse()
print(myList)

# sort()

item = myList.sort()
print(myList)

myList4 = [4,2,8,2,7,4]

print(myList4)
# item = myList4.sort()
print(myList4)

#  if i dont want to change the original list.

new_List = sorted(myList4)
print(myList4)
print(new_List)
print(myList4)

myList = [3] * 5
print(myList)


myList1 = [4] * 5
print(myList1)

List1 = myList + myList1
print(List1)

# slicing

myList = [1,2,3,4,5,6,7,8,9]
 
a = myList[4:7]
print(a)

a = myList[:7]
print(a)

a = myList[4:]
print(a)

a = myList[::2]
print(a)

a = myList[::-1]
print(a)

# copying a list

List_org = ["banana","cherry","apple"]

List_copy = List_org

# List_copy.append("lemon")

print(List_copy)

# print(List_org)





List_org = ["banana","cherry","apple"]

List_copy = List_org

List_copy.append("lemon")

print(List_copy)

print(List_org)

# here beacause = assaignement operator that change will appear in two lists.


# List Comprehension : an elegany and fast way to create a new list from an existing list with one line.

a = [1,2,3,4,5,6,7]
b = [i * i for i in a]

print(a)
print(b)

