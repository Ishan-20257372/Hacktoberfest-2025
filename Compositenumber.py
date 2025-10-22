def is_composite(n):
    """
    Checks if a given integer n is a composite number.
    A composite number is an integer greater than 1 
    that is not a prime number.
    """
    # Numbers less than 4 (0, 1, 2, 3) are not composite.
    # 0 and 1 are neither prime nor composite.
    # 2 and 3 are prime.
    if n < 4:
        return False
    
    # We only need to check for divisibility up to the square root of n.
    # If a number has a divisor greater than its square root, it must 
    # also have a divisor smaller than its square root.
    i = 2
    while i * i <= n:
        if n % i == 0:
            # Found a divisor other than 1 and n, so it's composite.
            return True
        i += 1
        
    # If no divisors were found up to sqrt(n), the number is prime, not composite.
    return False
