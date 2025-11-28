def show_args(func):
    def wrapper(*args, **kwargs):
            if len(args) == 0 and len(kwargs) == 0:
                print("function called with no args")
                return func()
            else:
                print(f"You called {func.__name__} with {args} and {kwargs}")
        
            return func(*args, **kwargs)
    return wrapper


def show_date(func):
    def wrapper(*args, **kwargs):
        from datetime import datetime
        print(f"You called {func.__name__} on {datetime.now()}")
        return func(*args, **kwargs)
    return wrapper


def check_args(func):
     def wrapper(*args, **kwargs):
       if len(args) >= 1 or len(kwargs) >= 1:
         return func(*args, **kwargs)
       else:
         print(f"You called the function {func.__name__} with less than 1 args")
         return 
     return wrapper

@show_args
def print_TEKCT():
    print("#TEKCT")

@show_date
def print_TEKCT1():
    print("#TEKCT1")

@check_args
def print_TEKCT2(x):
    print("#TEKCT2")


print_TEKCT()
print_TEKCT1()
print_TEKCT2(2)

