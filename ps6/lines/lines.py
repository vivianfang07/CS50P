import sys

if len(sys.argv) != 2:
    sys.exit("Too few or too many command-line arguments")

if not sys.argv[1].endswith(".py"):
    sys.exit("Not a Python file")

try:
    with open(sys.argv[1]) as file:
        lines = file.readlines()

except FileNotFoundError:
    sys.exit("File does not exist")

count = 0

for line in lines:
    line = line.lstrip()

    if line == "" or line.startswith("#"):
        continue

    count += 1

print(count)
