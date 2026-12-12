def count_odd_digits(n:int) -> int:
    if n == 0:
        return 0
    count = 0
    while n>0:
        unit_digit = n%10
        if unit_digit%2 == 1:
            count+=1 
    return count
