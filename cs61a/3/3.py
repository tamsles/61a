def is_prime(n):
    def f(i):
        if n % i == 0:
            return False
        elif i * i > n:
            return True
        else:
            return f(i + 1)
    return f(2)

print(is_prime(521))