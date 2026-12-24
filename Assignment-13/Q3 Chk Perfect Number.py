def main():

    no = int(input("Enter the number: "))

    sum = 0

    for i in range(1, no):
        if no % i == 0:
            sum = sum + i

    if sum == no:
        print("It is Perfect Number")
    else:
        print("It is NOT perfect Number")


if __name__ == "__main__":
    main()