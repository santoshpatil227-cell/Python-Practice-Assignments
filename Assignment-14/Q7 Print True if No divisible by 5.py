Div5 = lambda No: No % 5 == 0

def main():

    No = int(input("Enter a number: "))

    print(Div5(No))


if __name__ == "__main__":
    main()