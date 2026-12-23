def main():

    no = int(input("Enter a number: "))
    Ans = 0

    for i in range(1, no + 1):
        Ans = Ans + i

    print("Sum of natural numbers:", Ans)

if __name__ == "__main__":
    main()