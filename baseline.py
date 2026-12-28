"""Week 1: solve five integer problems using loops and conditions."""


def digit_sum(number):
    total = 0
    for digit in str(abs(number)):
        total += int(digit)
    return total


def is_prime(number):
    if number < 2:
        return False
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


def palindrome(number):
    if number < 0:
        return False
    reverse = 0
    remaining = number
    while remaining > 0:
        reverse = reverse * 10 + remaining % 10
        remaining //= 10
    return reverse == number


def gcd(a, b):
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def sum_multiples(limit):
    """Sum positive multiples of 3 or 5 strictly below limit."""
    total = 0
    for number in range(1, limit):
        if number % 3 == 0 or number % 5 == 0:
            total += number
    return total


cases = [
    (digit_sum, [(0,), (-407,), (2026,)], [0, 11, 10]),
    (is_prime, [(1,), (29,), (49,)], [False, True, False]),
    (palindrome, [(0,), (1221,), (-121,)], [True, True, False]),
    (gcd, [(48, 18), (0, 7), (-12, 8)], [6, 7, 4]),
    (sum_multiples, [(3,), (10,), (16,)], [0, 23, 60]),
]


def demo():
    print("Digit sum of -407       ", digit_sum(-407))
    print("Is 29 prime?            ", is_prime(29))
    print("Is 49 prime?            ", is_prime(49))
    print("Is 1221 a palindrome?   ", palindrome(1221))
    print("GCD of 48 and 18        ", gcd(48, 18))
    print("Sum below 16 (3 or 5)   ", sum_multiples(16))


def run_checks(verbose=False):
    total = passed = 0
    for function, inputs, expected in cases:
        count = 0
        for args, answer in zip(inputs, expected):
            actual = function(*args)
            ok = actual == answer
            count += ok
            if verbose or not ok:
                print(f"{function.__name__}{args} -> {actual} (expected {answer})")
        print(f"{function.__name__:22} {count}/{len(inputs)} passed")
        total += len(inputs)
        passed += count
    print(f"Total                  {passed}/{total} passed")
    if passed != total:
        raise SystemExit(1)


if __name__ == "__main__":
    import sys
    if "--demo" in sys.argv:
        demo()
    else:
        run_checks("--verbose" in sys.argv)
