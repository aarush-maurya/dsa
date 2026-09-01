import math


def digits(num: int) -> int:
    if num == 0:
        return 1
    digits = int(math.log10(abs(num)) + 1)
    return digits


num = int(input("Enter the number :"))
print(f"DIGITS : {digits(num)}")
