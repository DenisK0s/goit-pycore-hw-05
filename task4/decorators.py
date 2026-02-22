from functools import wraps

def input_error(func):
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError, IndexError:
            return "Enter the argument for the command"
        except KeyError:
            return "Invalid input! Try again"

    return inner