import sys


def is_odd_even(n):
    if n % 2 == 0:
        return "I'm Even."
    return "I'm Odd."


try:
    if len(sys.argv) > 2:
        raise AssertionError("more than one argument is provided")
    if len(sys.argv) == 2:
        try:
            n = int(sys.argv[1])
        except ValueError:
            raise AssertionError("argument is not an integer")
        print(is_odd_even(n))
except AssertionError as e:
    print(f"AssertionError: {e}")
