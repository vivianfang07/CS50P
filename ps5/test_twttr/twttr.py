def main():
    word = input("Input: ")
    print(shorten(word))


def shorten(word):
    result = ""

    for c in word:
        if c not in "aeiouAEIOU":
            result += c

    return result


if __name__ == "__main__":
    main()
