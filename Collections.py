# Collections : It is a special container data types, and provides alternatives with some additioanl functionality compared to the general bert and containers,like dictionaries,lists,or tuples.
# collections are  5 types : counter ,namedtuple,OrderDict,defaultdict,deque


# counter is a container that stores the elements as dictionary keys and their counts as dictionary values. 

from collections import Counter

a = "aaaaaaabbbbbbbbbbbbbbbbbccccccccccccc"
my_counter = Counter(a)

print(my_counter)


# items will give all key value pairs.
print(my_counter.items())
# keys will give only keys.
print(my_counter.keys())
print(my_counter.values())

print(my_counter)


print(my_counter.most_common(1))

print(my_counter.most_common(2))

print(my_counter.most_common(1)[0])
print(my_counter.most_common(1)[0][0])


# we can also have a list with all the different elements.

print(list(my_counter.elements()))


# namedtuple: it is easy to create and lightweight objectype similar to a struct.


from collections import namedtuple
Point =  namedtuple('Point', 'x,y')
pt = Point(1, -4)
print(pt)
print(pt.x)
print(pt.x,pt.y)


# ordereddict : it is just like a regular dictioanary,but they remember the order that the items were inserted.

from collections import OrderedDict
ordered_dict = OrderedDict()

ordered_dict['b'] = 2
ordered_dict['d'] = 4
ordered_dict['c'] = 3
ordered_dict['a'] = 1

print(ordered_dict)




ordered_dict = {}
ordered_dict['b'] = 2
ordered_dict['d'] = 4
ordered_dict['c'] = 3
ordered_dict['a'] = 1

print(ordered_dict)



# defaultdict : it is also simialr to usual dict but the only difference is it has default value if key has not been set yet.


from collections import defaultdict

d = defaultdict(int)
d['a'] = 1
d['b'] = 2

print(d['a'])
print(d['c']) #see here we are trying to access the access key where it is not present than it will give default value 0.


d = defaultdict(float)
d['a'] = 1
d['b'] = 2

print(d['a'])
print(d['c'])



d = defaultdict(list)
d['a'] = 1
d['b'] = 2

print(d['a'])
print(d['c'])




# d = {} #keyerror
# d['a'] = 1
# d['b'] = 2

# print(d['a'])
# print(d['c'])


# deque is double ended queue.And it can be used to add or remove the elements from both ends.

from collections import deque
d = deque()

d.append(1)
d.append(2)
print(d)


from collections import deque

d = deque()

d.append(1)
d.append(2)
d.appendleft(4)

print(d)

d.pop()
print(d)


d.popleft()
print(d)


d.clear()
print(d)


from collections import deque

d = deque()

d.append(1)
d.append(2)
d.appendleft(4)

print(d)

d.extend([5,6,7])
print(d)


d.extendleft([5,6,7])
print(d)



d.rotate(1)
print(d)


d.rotate(2)
print(d)




d.rotate(-1)
print(d)

