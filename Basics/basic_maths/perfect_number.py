def is_perfect_number(num : int) -> int:
    if num <= 0:
        return False
    factor_sum = 1
    for i in range(2, num):
        if num%i == 0:
            factor_sum += i
    return factor_sum == num

print(is_perfect_number(0))