"""Run the twenty examples and edge cases with python3 week2_tests.py."""
import week2_solutions as solve

tests = [
    (solve.second_largest, [
        (([9, 9, 6, 3],), 6), (([4, 4],), None),
        (([-8, -1, -3],), -3), (([],), None)]),
    (solve.common_numbers, [
        (([3, 1, 3, 2], [2, 3]), [3, 2]), (([1], [2]), []),
        (([], [1]), []), (([8, 8, 9], [8, 8]), [8])]),
    (solve.rotate_left, [
        (([1, 2, 3, 4], 5), [2, 3, 4, 1]), (([], 2), []),
        (([1, 2], 0), [1, 2]), (([1, 2, 3], -1), [3, 1, 2])]),
    (solve.first_unique, [
        (("swiss",), "w"), (("aabb",), None),
        (("",), None), (("AaA",), "a")]),
    (solve.longest_run, [
        (([2, 4, 1, 3, 5],), 3), (([],), 0),
        (([4, 4, 4],), 1), (([2, 3, 1],), 2)]),
]


def run(verbose=False):
    from copy import deepcopy
    total = passed = 0
    for function, cases in tests:
        wins = 0
        for args, expected in cases:
            before = deepcopy(args)
            try:
                actual = function(*args)
            except ValueError as error:
                actual = str(error)
            ok = actual == expected and args == before
            wins += int(ok)
            if verbose or not ok:
                print(function.__name__, before)
                print("Expected:", expected)
                print("Actual:  ", actual)
                print("Input unchanged:", args == before, "|", "PASS" if ok else "FAIL")
        print(f"{function.__name__:22} {wins}/{len(cases)} passed")
        passed += wins
        total += len(cases)
    print(f"Total                  {passed}/{total} passed")
    if passed != total:
        raise SystemExit(1)


if __name__ == "__main__":
    import sys
    run("--verbose" in sys.argv)
