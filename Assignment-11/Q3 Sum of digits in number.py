def main():

    no = input("Enter a number: ")
    Sum = 0

    for i in no:

        Sum = Sum + int(i)

    print("Sum of digits:", Sum)


if __name__ == "__main__":
    main()