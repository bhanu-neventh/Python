# lambda functions :  it is a small one line function that can have an input and will do some expression and then will return an output.


from itertools import groupby
def smaller_than_3(x):
    return x < 3

a = [1,2,3,4]
group_obj = groupby(a,key=lambda x: x<3)
for key, value in group_obj:
    print(key,list(value))


from itertools import groupby
persons = [{'name' : 'Max','age':25},{'name' : 'Min','age':25},{'name' : 'lux','age':28},{'name' : 'naini','age':29},]

group_obj = groupby(persons,key=lambda x: x['age'])
for key, value in group_obj:
    print(key,list(value))





# infinite iterators

from itertools import count,cycle,repeat


# a= [1,2,3]
# for i in cycle(a):
#     print(i)


# for i in count(10):
#     print(i)
#     if i == 15:
#        break 


a= [1,2,3]
for i in repeat(1, 4):
    print(i)


# lambda function is a small one line anonymous function that is defined without name, and it looks like this, lambda arguments: expression 


add10 = lambda x : x + 10
print(add10(5))

def add10_funct(x):
    return x + 10

# lambda function can also have multiple arguments.

mult = lambda x, y: x * y
print(mult(2,7))


# list : 

points2D = [(1,2),(15,1),(5,-1),(10,4)]
points2D_sorted = sorted(points2D)

print(points2D)
print(points2D_sorted)



points2D = [(1,2),(15,1),(5,-1),(10,4)]


points2D_sorted = sorted(points2D,key = lambda x: x[1])

print(points2D)
print(points2D_sorted)


# sum of each 
points2D = [(1,2),(15,1),(5,-1),(10,4)]
points2D_sorted = sorted(points2D, key = lambda x : x[0] + x[1])

print(points2D)
print(points2D_sorted)

# map function transforms each elemeent with a function.
# map(func, seq)

a = [1,2,3,4,5]
b = map(lambda x: x*2, a)
print(list(b))

c = [x*2 for x in a]
print(c)


# filter is a function also gets a function and sequence,this function writtens true or false and filter function writtens all elements for which the function evaluates to true.  

a = [1,2,3,4,5]
b = filter(lambda x: x%2==0, a)
print(list(b))

c = [x for x in a if x % 2 == 0]
print(c)

# reduce also takes funct and sequence.And it repeatedly applies the funct to the eleements and returns a single value.

from functools import reduce
a = [1,2,3,4]

product_a = reduce(lambda x,y: x*y, a)
print(product_a)

