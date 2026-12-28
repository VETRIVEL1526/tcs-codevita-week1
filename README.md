# TCS CodeVita Week 1

## Exercise and observations

Five exercises cover digit sums, prime checks, integer palindromes, greatest common divisors and sums of multiples.

A prime check must try the square root itself. The condition `divisor * divisor <= number` catches 7 as a divisor of 49. The sum below 16 includes 3, 5, 6, 9, 10, 12 and 15. Using one condition with `or` counts 15 only once, giving 60.

The tests also cover zero as an input to the GCD function, negative numbers and the lower limit for prime numbers.

## Run on macOS

Open Terminal in this folder. Only Python 3 and its standard library are needed.

```sh
python3 baseline.py --demo
python3 baseline.py
python3 baseline.py --verbose
```

## Baseline results

The run on 28 December 2026 used Python 3.14.3 on macOS. The full inputs, expected values and actual values are in [results.txt](results.txt).

```text
digit_sum              3/3 passed
is_prime               3/3 passed
palindrome             3/3 passed
gcd                    3/3 passed
sum_multiples          3/3 passed
Total                  15/15 passed
```

Each function has three checks. A failed check makes the program exit with a nonzero status.
