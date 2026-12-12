def is_armstrong(num: int):
    digits = []
    num_copy = num
    while num_copy > 0:
        digits.append(num_copy % 10)
        num_copy //= 10
    digit_power_sum = 0
    for digit in digits:
        digit_power_sum += digit ** (len(digits))

    return digit_power_sum == num
    