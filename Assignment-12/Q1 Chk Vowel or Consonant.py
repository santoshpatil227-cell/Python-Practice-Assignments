def main():

    ch = input("Enter a character: ").lower()

    if ch in "aeiou":
        print("It is Vowel")
    else:
        print("It is Consonant")


if __name__ == "__main__":
    main()