def main():

    no = input("Enter the number: ")

    Ans = " "

    for digit in no:
        Ans = digit + Ans

    print("Reversed number is: ",Ans)


if __name__ == "__main__":
    main()