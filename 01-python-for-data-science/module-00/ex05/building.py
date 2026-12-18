import sys
import string


def analyse(text: str) -> dict:
    """ analyse the text and return a dictionary with statistics """
    punctuation = sum(1 for char in text if char in string.punctuation)
    whitespace = sum(1 for char in text if char.isspace())
    digits = sum(1 for char in text if char.isdigit())
    uletters = sum(1 for char in text if char.isupper())
    lletters = sum(1 for char in text if char.islower())
    return {
        "total": len(text),
        "punctuation": punctuation,
        "whitespace": whitespace,
        "digits": digits,
        "uppercase": uletters,
        "lowercase": lletters
    }


def display(stats: dict):
    """ display the statistics of the text analysis """
    print(f"The text contains {stats['total']} characters:")
    print(f"{stats['uppercase']} upper letters")
    print(f"{stats['lowercase']} lower letters")
    print(f"{stats['punctuation']} punctuation marks")
    print(f"{stats['whitespace']} spaces")
    print(f"{stats['digits']} digits")


def main():
    """ read the input, analyse it and display the statistics """
    try:
        if len(sys.argv) > 2:
            raise AssertionError("Too many arguments")

    except AssertionError as e:
        print(f"AssertionError: {e}")
        sys.exit(1)

    try:
        if len(sys.argv) == 2 and sys.argv[1]:
            text = sys.argv[1]
        else:
            print("What is the text to count?")
            text = sys.stdin.readline()
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

    stats = analyse(text)
    display(stats)


if __name__ == "__main__":
    main()
