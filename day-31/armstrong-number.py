# 1. Basic Armstrong Number
def is_armstrong(n):
    original = n
    total = 0

    while n > 0:
        digit = n % 10
        total += digit ** 3
        n //= 10

    return total == original

print(is_armstrong(153))
print(is_armstrong(123))


# 2. Armstrong Number with Any Number of Digits
def check_armstrong(n):
    original = n
    power = len(str(n))
    total = 0

    while n > 0:
        digit = n % 10
        total += digit ** power
        n //= 10

    return total == original

print(check_armstrong(9474))


# 3. Armstrong Numbers in a Range
def find_armstrong(start, end):
    result = []

    for number in range(start, end + 1):
        if check_armstrong(number):
            result.append(number)

    return result

print("Armstrong Numbers:", find_armstrong(1, 10000))


# 4. Armstrong Number with User Input
number = int(input("Enter a number: "))

if number < 0:
    print("Please enter a positive number.")
elif check_armstrong(number):
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")


# 5. Count Armstrong Numbers
def count_armstrong(numbers):
    count = 0

    for number in numbers:
        if number >= 0 and check_armstrong(number):
            count += 1

    return count

numbers = [153, 123, 370, 407, 9474, 100]

print("Total Armstrong Numbers:", count_armstrong(numbers))