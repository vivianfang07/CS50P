import sys
import csv


def main():
    if len(sys.argv) != 3:
        sys.exit("Too few or too many command-line arguments")

    students = []

    try:
        with open(sys.argv[1]) as file:
            reader = csv.DictReader(file)

            for row in reader:
                last, first = row["name"].split(",")
                house = row["house"]

                students.append({
                    "first": first.strip(),
                    "last": last.strip(),
                    "house": house
                })

    except FileNotFoundError:
        sys.exit(f"Could not read {sys.argv[1]}")

    with open(sys.argv[2], "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["first", "last", "house"]
        )

        writer.writeheader()

        for student in students:
            writer.writerow(student)


if __name__ == "__main__":
    main()
