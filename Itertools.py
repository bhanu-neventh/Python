# itertools : the inner tools module is a collection of tools for handling iterators.simply put iterators are date types that can be used in for loop. 
# product,permutations,combinations,accumulate,groupby,and infinite iterators.



from itertools import product

a=[1,2]
b=[3,4]

prod = product(a,b)

print(prod)
print(list(prod))


a=[1,2]
b=[3]
prod = product(a,b,repeat = 2)

print(prod)
print(list(prod))



# permutations : it will return all possible orderings of an input.



from itertools import permutations

a=[1,2,3]
perm = permutations(a)
print(list(perm))

perm = permutations(a,2)
print(list(perm))


# combinations : will make all possible combinations with specified  length.

from itertools import combinations

a=[1,2,3,4]

comb = combinations(a,2)
print(list(comb))


from itertools import combinations, combinations_with_replacement

a=[1,2,3,4]

comb = combinations(a,2)
print(list(comb))
cobm_wr = combinations_with_replacement(a,2)
print(list(cobm_wr))


# accumulate : an iterator that returns accumulated sums, or any other bimnary function that i will give as input.

from itertools import accumulate
a = [1,2,3,4,5,6]
acc = accumulate(a)
print(a)
print(list(acc))

from itertools import accumulate
import operator
a = [1,2,3,4,5,6]
acc = accumulate(a, func = operator.mul)
print(a)
print(list(acc))

from itertools import accumulate
import operator
a = [1,2,6,4,5]
acc = accumulate(a, func = max)
print(a)
print(list(acc))


# groupby : that returns keys and groups.
from itertools import groupby
def smaller_than_3(x):
    return x < 3

a = [1,2,3,4]
group_obj = groupby(a,key=smaller_than_3)
for key, value in group_obj:
    print(key,list(value))










