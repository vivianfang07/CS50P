import sys
import csv
from tabulate import tabulate


def main():
    if len(sys.argv) != 2:
        sys.exit("Too few or too many command-line arguments")

    if not sys.argv[1].endswith(".csv"):
        sys.exit("Not a CSV file")

    try:
        with open(sys.argv[1]) as file:
            reader = csv.reader(file)
            headers = next(reader)
            print(tabulate(reader, headers, tablefmt="grid"))

    except FileNotFoundError:
        sys.exit("File does not exist")


if __name__ == "__main__":
    main()
