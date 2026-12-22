import sys
import os
from PIL import Image, ImageOps


def main():
    if len(sys.argv) != 3:
        sys.exit("Too few or too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    input_ext = os.path.splitext(input_file)[1].lower()
    output_ext = os.path.splitext(output_file)[1].lower()

    if input_ext not in [".jpg", ".jpeg", ".png"]:
        sys.exit("Invalid input")

    if output_ext not in [".jpg", ".jpeg", ".png"]:
        sys.exit("Invalid output")

    if input_ext != output_ext:
        sys.exit("Input and output have different extensions")

    try:
        with Image.open(input_file) as image:
            shirt = Image.open("shirt.png")
            image = ImageOps.fit(image, shirt.size)
            image.paste(shirt, shirt)
            image.save(output_file)

    except FileNotFoundError:
        sys.exit("Input does not exist")


if __name__ == "__main__":
    main()
