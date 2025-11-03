def fibonacci_generator():
    """Generate an infinite sequence of Fibonacci numbers."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b  # Move to next Fibonacci number

# Using the generator
fib_gen = fibonacci_generator()

# Generate the first 10 Fibonacci numbers
for _ in range(10):
    print(next(fib_gen))
