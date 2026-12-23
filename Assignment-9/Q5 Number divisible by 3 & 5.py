def main():

    no = int(input("Enter a number: "))

    if no % 3 == 0 and no % 5 == 0:
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by both 3 and 5")

if __name__ == "__main__":
    main()