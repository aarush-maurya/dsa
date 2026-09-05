def get_divisors(num: int) -> set:
    divisors = set()
    for i in range(1, int(num**(1/2)) + 1):
        if num%i == 0:
            divisors.add(i)
            divisors.add(num//i)
    return divisors

#using sets because they force unique elements