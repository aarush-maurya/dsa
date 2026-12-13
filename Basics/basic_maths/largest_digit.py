def get_largest_digit(n:int) -> int:
    maximum = n%10
    while n>0:
        unit_digit = n%10
        if unit_digit > maximum:
            maximum = unit_digit #as i can not use max()
        n //= 10
    return maximum