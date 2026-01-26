def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before call")
        result = func(*args, **kwargs)
        print("After call")
        return result
    return wrapper

@my_decorator
def add(a, b):
    "Our add function"
    return a + b




def add_milk_decorator(func):
     def wrapper():
         print("You add milk")
         func()
     return wrapper

def add_sugar_decorator(func):
    def wrapper():
        print('You add sugar')
        func()
    return wrapper

@add_milk_decorator 
@add_sugar_decorator
def coffee_machine():
    print("Here is your coffee")
coffee_machine()