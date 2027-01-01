"""Week 2 practice problems for TCS CodeVita. Run this file for examples."""


def second_largest(numbers):
    """Find the second distinct largest number or return None."""
    unique = sorted(set(numbers))
    if len(unique) < 2:
        return None
    return unique[-2]


def common_numbers(left, right):
    """Keep common values once, in the order of the left list."""
    available = set(right)
    answer = []
    for value in left:
        if value in available:
            answer.append(value)
            available.remove(value)
    return answer


def rotate_left(values, steps):
    """Rotate left by steps. Negative steps rotate right."""
    if not values:
        return []
    steps %= len(values)
    return values[steps:] + values[:steps]


def first_unique(word):
    """Return the first character that occurs once, or None."""
    counts = {}
    for char in word:
        counts[char] = counts.get(char, 0) + 1
    for char in word:
        if counts[char] == 1:
            return char
    return None


def longest_run(values):
    """Return the length of the longest strictly increasing adjacent run."""
    if not values:
        return 0
    current = best = 1
    for i in range(1, len(values)):
        if values[i] > values[i - 1]:
            current += 1
        else:
            current = 1
        best = max(best, current)
    return best


if __name__ == "__main__":
    print("2nd largest in [9,9,6,3]     ", second_largest([9, 9, 6, 3]))
    print("Common to [3,1,3,2] and [2,3]", common_numbers([3, 1, 3, 2], [2, 3]))
    print("Rotate [1,2,3,4] left by 5   ", rotate_left([1, 2, 3, 4], 5))
    print("First unique in swiss        ", first_unique("swiss"))
    print("Longest run in [2,4,1,3,5]   ", longest_run([2, 4, 1, 3, 5]))
