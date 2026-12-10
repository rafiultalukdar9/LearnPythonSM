# 1. Basic Fibonacci Using Function
def fibonacci(n):
    a, b = 0, 1

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

fibonacci(10)
print()


# 2. Fibonacci Using Return
def fibonacci(n):
    series = []
    a, b = 0, 1

    for i in range(n):
        series.append(a)
        a, b = b, a + b

    return series

result = fibonacci(10)
print("Fibonacci Series:", result)


# 3. Fibonacci Using Recursion
def fibonacci_recursive(n):
    if n <= 1:
        return n

    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

for i in range(10):
    print(fibonacci_recursive(i), end=" ")

print()


# 4. Fibonacci with User Input
def fibonacci_input(n):
    a, b = 0, 1
    series = []

    for i in range(n):
        series.append(a)
        a, b = b, a + b

    return series

number = int(input("Enter number of terms: "))

if number < 0:
    print("Please enter a positive number.")
else:
    print("Fibonacci Series:", fibonacci_input(number))


# 5. Find the Nth Fibonacci Number
def nth_fibonacci(n):
    a, b = 0, 1

    for i in range(n):
        a, b = b, a + b

    return a

print("10th Fibonacci Number:", nth_fibonacci(10))