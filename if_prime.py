def is_prime(number):
    # Step 1: handle numbers less than 2 (not prime)
    if number < 2:
        return False

    # Step 2: check divisibility
    for i in range(2, number):
        if number % i == 0:   # if divisible by i, it's not prime
            return False

    # Step 3: if no divisors found, it's prime
    return True


#Output
print(is_prime(2))   # True
print(is_prime(3))   # True
print(is_prime(4))   # False
print(is_prime(17))  # True
print(is_prime(20))  # False