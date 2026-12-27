# Strings : string is an ordered and immutable collection datatype that is used for text representation.

my_string = "Hello world"
print(my_string)


my_string = 'Hello world'
print(my_string)



my_string = 'I\'m a programmer'
print(my_string)


my_string = "I'm a programmer"
print(my_string)



my_string = """This is V.Bhanu Neventh from MCA graduate in 2024,
Later i came to hyderabad to do an internship in Truviq systems."""
print(my_string)



my_string = """This is V.Bhanu Neventh from MCA graduate in 2024,\
Later i came to hyderabad to do an internship in Truviq systems."""
print(my_string)


# to access charecters, or substrings, it's same like with list.

my_string = "Hello World"
char = my_string[0]
print(char)


char = my_string[1]
print(char)

char = my_string[-1]
print(char)

char = my_string[-2]
print(char)

# since strings are immutable, we can't change the charecter
# my_string[0] = 'h' # will get type error saying string doesn't support assaignment operator
# print(char)

# we can access a substring with slicing.


my_string = "I'm a programmer"
substring = my_string[2:5]
print(substring)

my_string = "I'm a programmer"
substring = my_string[:5]
print(substring)

my_string = "I'm a programmer"
substring = my_string[2:]
print(substring)

my_string = "I'm a programmer"
substring = my_string[::2]
print(substring)

my_string = "I'm a programmer"
substring = my_string[::2]
print(substring)


# we can also concatenate more than two string with "+"

my_string = "I'm a programmer"
name = "Bhanu"
sentence = my_string + " "+ name
print(sentence)


# iterate over a string


my_string = "I'm a programmer"

for i in my_string:
    print(i)

if 'e' in my_string:
    print("yes")
else:
    print("no")


# we can also check substrings
if 'prog' in my_string:
    print("yes")
else:
    print("no")


if 'grammer' in my_string:
    print("yes")
else:
    print("no")


if 'rampage' in my_string:
    print("yes")
else:
    print("no")


# usefull methods in string

my_string = '   Hello World   '

#strip() --> removes white spaces,this method doesn't change the original string
my_string = my_string.strip()
print(my_string)


my_string = 'Hello World'
# upper()

print(my_string.upper())

# lower
print(my_string.lower())

my_string = 'Hello World'

# startswith
print(my_string.startswith('Hello'))
print(my_string.startswith('World'))

# endswith
print(my_string.endswith('world'))
print(my_string.endswith('World'))

# find --> returns first occured element index.
print(my_string.find('o'))

print(my_string.find('rld'))


# if element not found than will get -1
print(my_string.find('b'))

print(my_string.count('o'))

print(my_string.replace("World","Universe"))

print(my_string)


print(my_string.replace("world","Universe"))




# list and strings :

my_string = 'How are you doing?'

my_list = my_string.split()

print(my_string)
print(my_list)



print(my_list)


new_string = ''.join(my_list)
print(new_string)


new_string = ' '.join(my_list)
print(new_string)



my_list = ['a'] * 6
print(my_list)



# bad

my_string = ''
for i in my_list:
    my_string += i
print(my_string)



# good

my_string = ''.join(my_list)
print(my_string)




# from timeit import default_timer as timer


# my_list = ['a'] * 10000000
# # print(my_list)

# # bad

# start = timer()

# my_string = ''
# for i in my_list:
#     my_string += i
# stop = timer()
# print(stop-start)

# # good


# start = timer()
# my_string = ''.join(my_list)

# stop = timer()
# print(stop-start)




# formatting strings

# %, .format(), f-strings

var = "Tom"
my_string = "The variable is %s" % var
print(my_string)



var = 3 
my_string = "The variable is %d" % var
print(my_string)


var = 3.1224
my_string = "The variable is %d" % var
print(my_string)



var = 3.1224
my_string = "The variable is %f" % var
print(my_string)



var = 3.12247487484839
my_string = "The variable is %f" % var
print(my_string)


var = 3.12247487484839
my_string = "The variable is %.2f" % var
print(my_string)



var = 3.12247487484839
my_string = "The variable is {}".format(var)
print(my_string)




var = 3.12247487484839
my_string = "The variable is {:.2f}".format(var)
print(my_string)




var = 3.12247487484839
var2 = 6
my_string = "The variable is {:.2f} and {}".format(var,var2)
print(my_string)





var = 3.12247487484839
var2 = 6
my_string = f"The variable is {var} and {var2}"
print(my_string)


var = 3.12247487484839
var2 = 6
my_string = f"The variable is {var*2} and {var2}"
print(my_string)





