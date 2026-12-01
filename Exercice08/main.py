def log_decorator(func):
    def wrapper():
        print("message AVANT exec de la fonction")
        result = func()
        print("message APRES exec de la fonction")
        return result
    return wrapper


@log_decorator
def function_test():
    print("Cette fonction ne prend pas d'arguments.")


function_test()
