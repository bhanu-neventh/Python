# exceptions:a python prgm terminates as soon as it encounters an error,and an error can be either a syntax error or an exception.

# syntax error : a syntax error occurs when the parser detects a syntactically incorrect statement.

# a = 5 print(a)

# a = 5
# print(a)


# even if a statement is syntactically correct,it may cause an error when it is executed and this is called exception.

# a = 5 + '10'
# print(a)


# import somemodule


# a = 5
# b = called


# f = open('somefile.txt')

# a = [1,2,3,4]
# a.remove(6)
# print(a)



# a = [1,2,3,4]
# a[8]
# print(a)


# my_dict = {'name':"bhanu"}
# my_dict['age']


# raising an exception, if you  want to force an exception to occur when a certain condition is met,then you can do  this with the race keyword.

# x = -5
# if x < 0:
#     raise Exception('x should be postive')


# x = 5
# if x < 0:
#     raise Exception('x should be postive')




# x = -5
# assert (x >= 0),'x is not positive'





# x = 5
# assert (x >= 0),'x is not positive'


# if we want to handle an exception, so you can catch exceptions with a try except block.

# try:
#     a = 5 / 0
# except:
#     print("An Error Occured happened")


# try:
#     a = 5 / 0
# except Exception as e:
#     print(e)



# try:
#     a = 5 / 1
#     b = a + '10'
# except ZeroDivisionError as e:
#     print(e)
# except TypeError as e:
#     print(e)

# try:
#     a = 5 / 0
#     b = a + '10'
# except ZeroDivisionError as e:
#     print(e)
# except TypeError as e:
#     print(e)

# try:
#     a = 5 / 1
#     b = a + 4
# except ZeroDivisionError as e:
#     print(e)
# except TypeError as e:
#     print(e)
# else:
#     print('everything is fine')


# try:
#     a = 5 / 1
#     b = a + 4
# except ZeroDivisionError as e:
#     print(e)
# except TypeError as e:
#     print(e)
# else:
#     print('everything is fine')
# finally:
#     print("cleaning up......")

# try:
#     a = 5 / 0
#     b = a + 4
# except ZeroDivisionError as e:
#     print(e)
# except TypeError as e:
#     print(e)
# else:
#     print('everything is fine')
# finally:
#     print("cleaning up......")



# how to define our own exceptions

# class ValueTooHighError(Exception):
#     pass


# def test_value(x):
#     if x > 100:
#         raise ValueTooHighError('Value is too high')


# test_value(200)


# class ValueTooHighError(Exception):
#     pass

# def test_value(x):
#     if x > 100:
#         raise ValueTooHighError('Value is too high')


# try:
#     test_value(200)
# except ValueTooHighError as e:
#     print(e)




class ValueTooHighError(Exception):
    pass

class ValueTooSmallError(Exception):
    def __init__(self, message, value):
        self.message = message
        self.value = value

def test_value(x):
    if x > 100:
        raise ValueTooHighError('Value is too high')
    if x < 5:
        raise ValueTooSmallError('Value is too small', x)

try:
    test_value(1)
except ValueTooHighError as e:
    print(e)
except ValueTooSmallError as e:
    print(e.message,e.value)









