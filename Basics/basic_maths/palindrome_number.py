def is_palindrome(num: int) -> bool:
    number_copy = num
    reversed_number = 0
    while num > 0:
        unit_digit = num % 10
        reversed_number = reversed_number * 10 + unit_digit
        num //= 10

    return reversed_number == number_copy
