# 1. Basic Prime Number Using Function
def is_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

print(is_prime(7))
print(is_prime(10))


# 2. Prime Number Using Return
def check_prime(n):
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return n > 1

result = check_prime(13)
print("Prime:", result)


# 3. Prime Numbers in a Range
def prime_numbers(start, end):
    primes = []

    for number in range(start, end + 1):
        if number < 2:
            continue

        for i in range(2, int(number ** 0.5) + 1):
            if number % i == 0:
                break
        else:
            primes.append(number)

    return primes

print("Prime Numbers:", prime_numbers(1, 50))


# 4. Prime Number with User Input
def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True

number = int(input("Enter a number: "))

if is_prime(number):
    print("Prime Number")
else:
    print("Not a Prime Number")


# 5. Count Prime Numbers
def count_primes(numbers):
    count = 0

    for number in numbers:
        if number < 2:
            continue

        for i in range(2, int(number ** 0.5) + 1):
            if number % i == 0:
                break
        else:
            count += 1

    return count

numbers = [2, 3, 4, 5, 7, 9, 11, 15, 17]

print("Total Prime Numbers:", count_primes(numbers))


# 6. Find the Nth Prime Number
def nth_prime(n):
    count = 0
    number = 1

    while count < n:
        number += 1

        for i in range(2, int(number ** 0.5) + 1):
            if number % i == 0:
                break
        else:
            count += 1

    return number

print("10th Prime Number:", nth_prime(10))