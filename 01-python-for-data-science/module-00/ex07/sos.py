import sys

NESTED_MORSE = {
    " ": "/ ",
    "A": ".- ",
    "B": "-... ",
    "C": "-.-. ",
    "D": "-.. ",
    "E": ". ",
    "F": "..-. ",
    "G": "--. ",
    "H": ".... ",
    "I": ".. ",
    "J": ".--- ",
    "K": "-.- ",
    "L": ".-.. ",
    "M": "-- ",
    "N": "-. ",
    "O": "--- ",
    "P": ".--. ",
    "Q": "--.- ",
    "R": ".-. ",
    "S": "... ",
    "T": "- ",
    "U": "..- ",
    "X": "-..- ",
    "V": "...- ",
    "W": ".-- ",
    "Y": "-.-- ",
    "Z": "--.. ",
    "1": ".---- ",
    "2": "..--- ",
    "3": "...-- ",
    "4": "....- ",
    "5": "..... ",
    "6": "-.... ",
    "7": "--... ",
    "8": "---.. ",
    "9": "----. ",
    "0": "----- "
}


def validate_string(text):
    """validate the string"""
    for char in text:
        assert char.upper() in NESTED_MORSE, "the string is not valid"


def morse(text):
    """convert the string to morse code"""
    morse_code = []
    for char in text:
        morse_code.append(NESTED_MORSE[char.upper()])

    return "".join(morse_code).strip()


def main():
    """main of the sos program"""
    try:
        assert len(sys.argv) == 2, "the arguments are bad"
        text = sys.argv[1]
        validate_string(text)
        print(morse(text))
    except AssertionError:
        print("AssertionError: the arguments are bad")
        sys.exit(1)


if __name__ == "__main__":
    main()
