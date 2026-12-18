import sys
from ft_filter import ft_filter


def main():
    """Main function to filter words based on length."""
    try:
        assert len(sys.argv) == 3, "the arguments are bad"
        text = sys.argv[1]
        n = int(sys.argv[2])
        words = [word for word in text.split()]
        result = ft_filter(lambda word: len(word) > n, words)
        print(list(result))
    except (AssertionError, ValueError):
        print("AssertionError: the arguments are bad")


if __name__ == "__main__":
    main()
