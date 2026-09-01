def reverse_number(num: int) -> int:
    reversed_num = 0
    while num > 0:
        unit_digit = num % 10
        reversed_num *= 10
        reversed_num += unit_digit
        num //= 10
    return reversed_num

print(reverse_number(-902))