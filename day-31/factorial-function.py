# 1. Basic Factorial Using Function
def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result

print("Factorial:", factorial(5))


# 2. Factorial Using Recursion
def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial_recursive(n - 1)

print("Recursive Factorial:", factorial_recursive(5))


# 3. Factorial with User Input
def calculate_factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result

number = int(input("Enter a number: "))

if number < 0:
    print("Factorial is not defined for negative numbers.")
else:
    print("Factorial:", calculate_factorial(number))


# 4. Factorial Using While Loop
def factorial_while(n):
    result = 1

    while n > 1:
        result *= n
        n -= 1

    return result

print("While Loop Factorial:", factorial_while(6))


# 5. Factorial with Multiple Numbers
def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result

numbers = [3, 4, 5, 6]

for num in numbers:
    print(f"{num}! =", factorial(num))