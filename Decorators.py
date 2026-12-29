# Decorators : Two different decorators, 1.Function Decorator(it is more common) and 2.Class Decorator.


# @mydecorator
# def doSomething():
#     pass

# This decorator is a function that takes another function as argument and extends the behavior of this function without explicitly modifying it.So in other words,it allows you to add new functionality to an existing function.abs

# functions in py are 1st class objects this means like any other obj they can be defined inside another function passed as an argument to another function,and even returned from other function.




# def start_end_decorator(funct):

#     def wrapper():

#         print('Start')
#         funct()
#         print('End')
#     return wrapper

# def print_name():
#     print('Bhanu Neventh')


# print_name = start_end_decorator(print_name)
# print_name()



# def start_end_decorator(funct):

#     def wrapper():

#         print('Start')
#         funct()
#         print('End')
#     return wrapper

# @start_end_decorator
# def print_name():
#     print('Bhanu Neventh')


# print_name()



# import functools

# def start_end_decorator(funct):

#     @functools.wraps(funct)
#     def wrapper(*args,**kwargs):

#         print('Start')
#         results = funct(*args,**kwargs)
#         print('End')
#         return results
#     return wrapper

# @start_end_decorator
# def add5(x):
#     return x + 5


# results = add5(10)
# print(results)
# print(help(add5))
# print(add5.__name__)


# import functools


# def repeat(num_times):
#     def decorator_repeat(func):

#         @functools.wraps(func)
#         def wrapper(*args,**kwargs):
#             for _ in range(num_times):
#                 result = func(*args,**kwargs)
#             return result
#         return wrapper
#     return decorator_repeat



# @repeat(num_times=3)
# def greet(name):

#     print(f'Hello {name}')

# greet('Bhanu neventh')




# nested decorators : stack decorators on top of each other.


# import functools
# def start_end_decorator(func):

#     @functools.wraps(func)
#     def wrapper(*args,**kwargs):
#         print('Start')
#         result = func(*args,**kwargs)
#         print('End')
#         return result
#     return wrapper


# def debug(func):
#     @functools.wraps(func)
#     def wrapper(*args, **kwargs):
#         args_repr = [repr(a) for a in args]
#         kwargs_repr = [f"{k}={v!r}" for k,v in kwargs.items()]
#         signature = ", ".join(args_repr + kwargs_repr)
#         print(f"Calling {func.__name__}({signature})")
#         result = func(*args, **kwargs)
#         print(f"{func.__name__!r} returned {result!r}")
#         return result
#     return wrapper

# @debug
# @start_end_decorator
# def say_hello(name):
#     greeting = f'Hello {name}'
#     print(greeting)
#     return greeting

# say_hello('Bhanu Neventh')


# class decorator : They are typically used if we want to maintain and update a state.

class CountCalls:

    def __init__(self, func):
        self.func = func
        self.num_calls = 0 

    def __call__(self, *args, **kwargs):
        self.num_calls += 1
        print(f'This is executed {self.num_calls} times')
        return self.func(*args, **kwargs)



@CountCalls
def say_hello():
    print('Hello')

say_hello()
say_hello()



