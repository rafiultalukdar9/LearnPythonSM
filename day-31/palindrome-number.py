# 1. Basic Palindrome Number
def is_palindrome(n):
    original = n
    reverse = 0

    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n //= 10

    return original == reverse

print(is_palindrome(121))
print(is_palindrome(123))


# 2. Palindrome Using String
def check_palindrome(n):
    return str(n) == str(n)[::-1]

print(check_palindrome(1331))


# 3. Palindrome Numbers in a Range
def find_palindromes(start, end):
    result = []

    for number in range(start, end + 1):
        if check_palindrome(number):
            result.append(number)

    return result

print(find_palindromes(1, 200))


# 4. Palindrome with User Input
number = int(input("Enter a number: "))

if number < 0:
    print("Please enter a positive number.")
elif check_palindrome(number):
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")


# 5. Count Palindrome Numbers
def count_palindromes(numbers):
    count = 0

    for number in numbers:
        if number >= 0 and check_palindrome(number):
            count += 1

    return count

numbers = [121, 123, 1331, 456, 777, 100]

print("Total Palindromes:", count_palindromes(numbers))