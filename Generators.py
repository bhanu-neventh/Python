# Generators : Generators are the functions that return an object that can be iterated over.And the special thing is that they generate the items inside the object lazily,which means they generate theitems only one at a time and only when you ask for it.And because of thus,they are much more memory efficient than other sequence objects when you have to deal with large data sets.They are powerful advanced python technique.      



# def mygenerator():

#     yield 1
#     yield 2
#     yield 3

# g = mygenerator()

# # for i in g:
# #     print(i)

# value = next(g)  # this will print 1 ,this will execute the function and runs untill it reaches the first yield statement.And here,it returns the value and pauses at this line.
# print(value)

# value = next(g)
# print(value)


# value = next(g)
# print(value)


# # value = next(g) #this will raise a stop iteration,because a generator object will always raise a stop iteration if it does not reach another yield statemeent.
# # print(value)

# # you can also use them as inouts to other functions that take iterables.



# def mygenerator():

#     yield 4
#     yield 1
#     yield 2
#     yield 3

# g = mygenerator()

# # print(sum(g))

# print(sorted(g))  # This will create and return a new list with all the objects in a sorted order.


# def countdown(num):
#     print('Starting')
#     while num > 0:
#         yield num
#         num -= 1


# cd = countdown(4)

# value = next(cd)
# print(value)

# print(next(cd))
# print(next(cd))
# print(next(cd))

# # print(next(cd))


# generator are very memory efficient.So they save a lot of memeory when you work with large data. 

# def firstHand(n):

#     nums = []
#     num = 0
#     while num < n:
#         nums.append(num)
#         num += 1
#     return nums

# print(firstHand(10))
# print(sum(firstHand(10)))

# this above will take a lot of memory so better to go with generators.abs

# import sys
# def firstHand_Generator(n):

#     num = 0
#     while num < n:
#         yield num
#         num += 1


# print(sys.getsizeof((firstHand_Generator(10))))
# print(sys.getsizeof((sum(firstHand_Generator(10)))))

# print(sum(firstHand_Generator(10)))   





# def fibonacci(limit):

#     # 0 1 1 2 3 5 8 13 

#     a,b = 0,1
#     while a < limit:
#         yield a 
#         a, b = b,a + b

# fib = fibonacci(30)

# for i in fib:
#     print(i)



# Generator Expressions : Generator expressions are written the same way, like list comprehensions, but with parentheses instead of squre brackets.

# mygenerator = (i for i in range(10) if i % 2 == 0)

# for i in mygenerator:
#     print(i)


# myList = [i for i in range(10) if i % 2 == 0]
# print(myList)



# import sys

# mygenerator = (i for i in range(100000) if i % 2 == 0)

# print(sys.getsizeof(mygenerator))

# myList = [i for i in range(1000000) if i % 2 == 0]
# print(sys.getsizeof(myList))





    




