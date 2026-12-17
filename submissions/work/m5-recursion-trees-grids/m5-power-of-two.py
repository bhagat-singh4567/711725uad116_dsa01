def is_power_of_two(n):
    # base cases
    if n == 1:
        return True
    if n <= 0 or n % 2 != 0:
        return False
    # smaller step: is n // 2 a power of two?
    return is_power_of_two(n // 2)


print(is_power_of_two(1))   # Output: True
print(is_power_of_two(16))  # Output: True
print(is_power_of_two(3))   # Output: False
