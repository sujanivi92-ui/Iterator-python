import time

# Decorator function
def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} executed in {end_time - start_time:.4f} seconds")
        return result
    return wrapper

# Example function to demonstrate the decorator
@timer_decorator
def long_running_function():
    time.sleep(2)  # Simulate a time-consuming process
    return "Task Completed"

# Call the decorated function
print(long_running_function())
